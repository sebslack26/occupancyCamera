#!/usr/bin/env python3
"""Prototype for AC-2: Detection logic with confidence threshold, per-camera limits, hysteresis."""

from collections import defaultdict
import time

class DetectionEngine:
    def __init__(self, confidence_threshold=0.7, max_alerts_per_camera=3, hysteresis_window=5, cooldown=10):
        self.confidence_threshold = confidence_threshold
        self.max_alerts_per_camera = max_alerts_per_camera
        self.hysteresis_window = hysteresis_window  # seconds to confirm sustained detection
        self.cooldown = cooldown  # seconds between alerts per camera
        self.camera_state = defaultdict(lambda: {'last_alert': 0, 'alert_count': 0, 'high_conf_start': None})

    def should_alert(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        
        state = self.camera_state[camera_id]
        
        # Confidence threshold
        if confidence < self.confidence_threshold:
            state['high_conf_start'] = None
            return False
        
        # Hysteresis: require sustained high confidence
        if state['high_conf_start'] is None:
            state['high_conf_start'] = timestamp
            return False
        if timestamp - state['high_conf_start'] < self.hysteresis_window:
            return False
        
        # Per-camera limits and cooldown
        if state['alert_count'] >= self.max_alerts_per_camera:
            return False
        if timestamp - state['last_alert'] < self.cooldown:
            return False
        
        # Trigger alert
        state['last_alert'] = timestamp
        state['alert_count'] += 1
        state['high_conf_start'] = None
        return True

    def reset_camera(self, camera_id):
        if camera_id in self.camera_state:
            del self.camera_state[camera_id]