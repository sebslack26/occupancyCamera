import time
import random

# Simulated zones for CAM-481
zones = {
    'Warehouse': {'count': 0, 'limit': 20},
    'Office': {'count': 0, 'limit': 15},
    'Lobby': {'count': 0, 'limit': 30}
}

debounce_seconds = 10
last_alert_time = {}

def simulate_counts():
    for zone in zones:
        # Simulate random count changes
        zones[zone]['count'] = random.randint(0, 35)

def check_alerts():
    current_time = time.time()
    for zone, data in zones.items():
        count = data['count']
        limit = data['limit']
        if count > limit:
            if zone not in last_alert_time or (current_time - last_alert_time[zone]) > debounce_seconds:
                last_alert_time[zone] = current_time
                print(f"ALERT: {count} people in {zone} (limit {limit})")
                # In real: trigger Slack alert with buttons

# Main loop simulation
for _ in range(5):
    simulate_counts()
    check_alerts()
    time.sleep(2)
    print("Current counts:", {z: d['count'] for z, d in zones.items()})