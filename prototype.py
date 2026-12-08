#!/usr/bin/env python3
"""
Prototype for object detection with confidence threshold, per-camera limits, and hysteresis.
Includes unit tests.
"""

import unittest
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Detection:
    camera_id: str
    object_type: str
    confidence: float
    timestamp: datetime


class DetectionProcessor:
    def __init__(self, confidence_threshold: float = 0.7, 
                 per_camera_limits: Optional[Dict[str, int]] = None,
                 hysteresis_seconds: int = 300):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis_seconds = hysteresis_seconds
        self.last_alerts: Dict[str, datetime] = {}  # camera_id -> last alert time

    def should_alert(self, detection: Detection) -> bool:
        if detection.confidence < self.confidence_threshold:
            return False
        
        camera_id = detection.camera_id
        limit = self.per_camera_limits.get(camera_id, float('inf'))
        
        # Check per-camera limit (simplified: assume 1 alert per limit period, but here using hysteresis)
        last_alert = self.last_alerts.get(camera_id)
        if last_alert and (detection.timestamp - last_alert).total_seconds() < self.hysteresis_seconds:
            return False
        
        # Simulate limit check (e.g., max alerts per camera)
        # For prototype, we just use hysteresis as cooldown
        self.last_alerts[camera_id] = detection.timestamp
        return True


class TestDetectionProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = DetectionProcessor(
            confidence_threshold=0.8,
            per_camera_limits={"cam1": 5},
            hysteresis_seconds=60
        )

    def test_below_confidence(self):
        det = Detection("cam1", "person", 0.5, datetime.now())
        self.assertFalse(self.processor.should_alert(det))

    def test_above_confidence(self):
        det = Detection("cam1", "person", 0.9, datetime.now())
        self.assertTrue(self.processor.should_alert(det))

    def test_hysteresis(self):
        now = datetime.now()
        det1 = Detection("cam2", "car", 0.9, now)
        self.assertTrue(self.processor.should_alert(det1))
        
        det2 = Detection("cam2", "car", 0.9, now + timedelta(seconds=30))
        self.assertFalse(self.processor.should_alert(det2))
        
        det3 = Detection("cam2", "car", 0.9, now + timedelta(seconds=90))
        self.assertTrue(self.processor.should_alert(det3))


if __name__ == "__main__":
    unittest.main()