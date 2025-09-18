# Import modules

import os
import sys


# Establish SUMO path
if 'SUMO_HOME' in os.environ:
    tools = os.path.join(os.environ['SUMO_HOME'], 'tools')
    sys.path.append(tools)
else:
    sys.exit("Please declare environment variable 'SUMO_HOME'")


# Import TraCI

import traci

# SUMO configuration

Sumo_config = [
    'sumo-gui',          # use 'sumo' for headless
    '-c', 'net.sumocfg', 
    '--step-length', '1'  # simulation step = 1 second
]


# Start SUMO
traci.start(Sumo_config)


# Variables
step_count = 0
print_interval = 5  # print stats every 5 seconds


# Functions

def lane_stats():
    """Prints vehicle count, density, and halting vehicles for each lane."""
    lane_ids = traci.lane.getIDList()
    print(f"\n--- Step {step_count} (Simulation Time: {traci.simulation.getTime()}s) ---")
    for lane_id in lane_ids:
        vehicle_count = traci.lane.getLastStepVehicleNumber(lane_id)
        lane_length = traci.lane.getLength(lane_id)
        halting_vehicles = traci.lane.getLastStepHaltingNumber(lane_id)
        density = (vehicle_count / lane_length) * 1000 if lane_length > 0 else 0
        print(f"Lane: {lane_id}")
        print(f"  Vehicle count   : {vehicle_count}")
        print(f"  Vehicle density : {density:.2f} vehicles/km")
        print(f"  Halting vehicles: {halting_vehicles}")
        print("-" * 40)

def traffic_light_stats():
    """Prints state of all traffic lights."""
    tls_ids = traci.trafficlight.getIDList()
    if not tls_ids:
        print("No traffic lights found in this network.")
    else:
        for tls_id in tls_ids:
            state = traci.trafficlight.getRedYellowGreenState(tls_id)
            readable = state.replace("G", "Green ").replace("r", "Red ").replace("y", "Yellow ").replace("s", "Stop ")
            print(f"Traffic Light {tls_id}: {state}  -->  {readable}")


# Simulation loop
while traci.simulation.getMinExpectedNumber() > 0:
    traci.simulationStep()  # advance simulation by 1 second
    step_count += 1
    
    # Print every 5 seconds
    if step_count % print_interval == 0:
        lane_stats()
        traffic_light_stats()


# Close connection

traci.close()
print("✅ Simulation ended")