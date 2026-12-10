#!/usr/bin/env python3
"""
AC-2 Prototype: Detection with confidence threshold, per-camera limits, hysteresis.
"""

import time
from collections import defaultdict
from typing import Dict, List, Optional


class DetectionPrototype:
    def __init__(self, confidence_threshold: float = 0.7, hysteresis: int = 3):
        self.confidence_threshold = confidence_threshold
        self.hysteresis = hysteresis
        self.camera_limits: Dict[str, int] = {}  # per-camera max detections
        self.camera_counts: Dict[str, int] = defaultdict(int)
        self.camera_states: Dict[str, List[bool]] = defaultdict(list)  # for hysteresis

    def set_camera_limit(self, camera_id: str, limit: int):
        self.camera_limits[camera_id] = limit

    def process_detection(self, camera_id: str, confidence: float, timestamp: Optional[float] = None) -> bool:
        if timestamp is None:
            timestamp = time.time()

        if confidence < self.confidence_threshold:
            return False

        # Per-camera limit
        limit = self.camera_limits.get(camera_id, float('inf'))
        if self.camera_counts[camera_id] >= limit:
            return False

        # Hysteresis: require N consecutive detections above threshold
        state = self.camera_states[camera_id]
        state.append(True)
        if len(state) > self.hysteresis:
            state.pop(0)
        if len(state) < self.hysteresis or not all(state):
            return False

        self.camera_counts[camera_id] += 1
        return True

    def reset_camera(self, camera_id: str):
        self.camera_counts[camera_id] = 0
        self.camera_states[camera_id] = []


if __name__ == "__main__":
    proto = DetectionPrototype(confidence_threshold=0.8, hysteresis=2)
    proto.set_camera_limit("cam1", 5)
    print(proto.process_detection("cam1", 0.9))  # True after hysteresis
