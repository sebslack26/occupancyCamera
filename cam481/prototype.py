# CAM-481 Python Prototype
# Simulated counts for 3 zones with debounce logic

import time
import random

ZONES = ['Zone A', 'Zone B', 'Zone C']
THRESHOLD = 10
DEBOUNCE_COUNT = 3  # consecutive readings above threshold

counts = {zone: 0 for zone in ZONES}
debounce_counters = {zone: 0 for zone in ZONES}


def simulate_count(zone):
    # Simulate fluctuating counts
    change = random.randint(-2, 3)
    counts[zone] = max(0, counts[zone] + change)
    return counts[zone]


def check_alert(zone, count):
    if count > THRESHOLD:
        debounce_counters[zone] += 1
        if debounce_counters[zone] >= DEBOUNCE_COUNT:
            return True
    else:
        debounce_counters[zone] = 0
    return False


def main():
    print("Starting zone monitoring simulation for CAM-481...")
    for i in range(20):  # simulate 20 readings
        print(f"\nReading {i+1}:")
        for zone in ZONES:
            count = simulate_count(zone)
            print(f"{zone}: {count}")
            if check_alert(zone, count):
                print(f"ALERT: {zone} exceeded threshold {THRESHOLD} for {DEBOUNCE_COUNT} consecutive readings!")
        time.sleep(0.5)  # simulate time between readings


if __name__ == "__main__":
    main()