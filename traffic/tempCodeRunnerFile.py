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