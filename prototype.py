#!/usr/bin/env python3
"""
CAM-481: Python prototype for zone count monitoring with debounce.
Simulates 3 zones (A, B, C) with random counts and debounce logic.
"""

import time
import random

ZONES = ['A', 'B', 'C']
THRESHOLD = 10
DEBOUNCE_SECONDS = 30

last_alert_time = {zone: 0 for zone in ZONES}

def simulate_counts():
    return {zone: random.randint(0, 15) for zone in ZONES}

def check_and_alert(counts):
    current_time = time.time()
    for zone, count in counts.items():
        if count > THRESHOLD:
            if current_time - last_alert_time[zone] > DEBOUNCE_SECONDS:
                print(f"ALERT: Zone {zone} count {count} exceeds threshold {THRESHOLD}")
                last_alert_time[zone] = current_time
            else:
                print(f"Debounced alert for Zone {zone}")
        else:
            print(f"Zone {zone}: {count} (normal)")

def main():
    print("Starting CAM-481 prototype simulation...")
    for _ in range(10):
        counts = simulate_counts()
        print(f"Current counts: {counts}")
        check_and_alert(counts)
        time.sleep(5)

if __name__ == "__main__":
    main()