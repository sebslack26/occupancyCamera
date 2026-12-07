import time
import random

class PeopleCounter:
    def __init__(self):
        self.zones = {
            'Warehouse': {'count': 0, 'limit': 20},
            'Loading Dock': {'count': 0, 'limit': 15},
            'Storage Area': {'count': 0, 'limit': 10}
        }
        self.debounce_times = {}
        self.debounce_interval = 5  # seconds

    def simulate_count(self, zone, new_count):
        current_time = time.time()
        if zone in self.debounce_times and current_time - self.debounce_times[zone] < self.debounce_interval:
            return False  # debounced
        
        self.zones[zone]['count'] = new_count
        self.debounce_times[zone] = current_time
        
        if new_count > self.zones[zone]['limit']:
            self.trigger_alert(zone, new_count)
        return True

    def trigger_alert(self, zone, count):
        print(f"ALERT: {count} people in {zone} (limit: {self.zones[zone]['limit']})")

# Simulation
counter = PeopleCounter()
for _ in range(10):
    zone = random.choice(list(counter.zones.keys()))
    count = random.randint(0, 30)
    if counter.simulate_count(zone, count):
        print(f"Updated {zone} to {count}")
    time.sleep(1)

# Example alert
counter.simulate_count('Warehouse', 27)