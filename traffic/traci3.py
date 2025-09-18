# Step 1: Add modules to provide access to specific libraries and functions
import os   # Module provides functions to handle file paths, directories, environment variables
import sys  # Module provides access to Python-specific system parameters and functions

# Step 2: Establish path to SUMO (SUMO_HOME)
if 'SUMO_HOME' in os.environ:
    tools = os.path.join(os.environ['SUMO_HOME'], 'tools')
    sys.path.append(tools)
else:
    sys.exit("Please declare environment variable 'SUMO_HOME'")

# Step 3: Add Traci module to provide access to specific libraries and functions
import traci  # TraCI provides runtime interaction with SUMO

# Step 4: Define Sumo configuration
Sumo_config = [
    'sumo-gui',
    '-c', 'net.sumocfg',
    '--step-length', '5',
    '--delay', '500',
    '--lateral-resolution', '0.1'
]

# Step 5: Open connection between SUMO and Traci
traci.start(Sumo_config)

# Step 6: Define Variables
step_count = 0

# Step 7: Define Functions
def lane_stats():
    """Prints vehicle count, density and halting vehicles for each lane."""
    global step_count
    step_count += 1
    lane_ids = traci.lane.getIDList()  # get all lanes
    print(f"\n--- Step {step_count} ---")
    for lane_id in lane_ids:
        vehicle_count = traci.lane.getLastStepVehicleNumber(lane_id)
        lane_length = traci.lane.getLength(lane_id)
        halting_vehicles = traci.lane.getLastStepHaltingNumber(lane_id)

        # density in vehicles/km
        density = (vehicle_count / lane_length) * 1000 if lane_length > 0 else 0

        print(f"Lane: {lane_id}")
        print(f"  Vehicle count   : {vehicle_count}")
        print(f"  Vehicle density : {density:.2f} vehicles/km")
        print(f"  Halting vehicles: {halting_vehicles}")
        print("-" * 40)

def traffic_light_stats():
    """Prints the state of all traffic lights in the network."""
    tls_ids = traci.trafficlight.getIDList()
    if not tls_ids:
        print("No traffic lights found in this network.")
    else:
        for tls_id in tls_ids:
            state = traci.trafficlight.getRedYellowGreenState(tls_id)
            # Convert shorthand (G,r,y,s) to readable format
            readable = state.replace("G", "Green ").replace("r", "Red ").replace("y", "Yellow ").replace("s", "Stop ")
            print(f"Traffic Light {tls_id}: {state}  -->  {readable}")

# Step 8: Take simulation steps until there are no more vehicles in the network
while traci.simulation.getMinExpectedNumber() > 0:
    traci.simulationStep()  # Move simulation forward 1 step
    lane_stats()
    traffic_light_stats()

# Step 9: Close connection between SUMO and Traci
traci.close()
