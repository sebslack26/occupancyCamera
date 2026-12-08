#!/usr/bin/env python3
"""Prototype for AC-2: Detection logic with confidence threshold, per-camera limits, hysteresis."""

import time
from collections import defaultdict
from typing import Dict, List, Optional

class DetectionProcessor:
    def __init__(self, confidence_threshold: float = 0.7, 
                 max_alerts_per_camera: int = 5, 
                 time_window: int = 60,
                 hysteresis_on: float = 0.8, 
                 hysteresis_off: float = 0.6):
        self.confidence_threshold = confidence_threshold
        self.max_alerts_per_camera = max_alerts_per_camera
        self.time_window = time_window
        self.hysteresis_on = hysteresis_on
        self.hysteresis_off = hysteresis_off
        self.camera_alerts: Dict[str, List[float]] = defaultdict(list)
        self.camera_state: Dict[str, bool] = defaultdict(lambda: False)  # True = alerting

    def process_detection(self, camera_id: str, confidence: float, timestamp: Optional[float] = None) -> bool:
        if timestamp is None:
            timestamp = time.time()
        
        # Confidence threshold check
        if confidence < self.confidence_threshold:
            return False
        
        # Hysteresis logic
        current_state = self.camera_state[camera_id]
        if current_state:
            if confidence < self.hysteresis_off:
                self.camera_state[camera_id] = False
                return False
        else:
            if confidence < self.hysteresis_on:
                return False
            self.camera_state[camera_id] = True
        
        # Per-camera limit check
        now = timestamp
        self.camera_alerts[camera_id] = [t for t in self.camera_alerts[camera_id] if now - t < self.time_window]
        if len(self.camera_alerts[camera_id]) >= self.max_alerts_per_camera:
            return False
        
        self.camera_alerts[camera_id].append(now)
        return True

if __name__ == "__main__":
    processor = DetectionProcessor()
    print(processor.process_detection("cam1", 0.9))  # True
    print(processor.process_detection("cam1", 0.5))  # False (below threshold)