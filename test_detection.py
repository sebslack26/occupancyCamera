#!/usr/bin/env python3
"""Tests for AC-2 prototype."""

import unittest
import time
from detection_prototype import DetectionSystem, CameraConfig

class TestDetectionSystem(unittest.TestCase):
    def setUp(self):
        self.system = DetectionSystem(confidence_threshold=0.8)
        self.system.add_camera(CameraConfig("cam1", max_detections_per_hour=2, hysteresis_seconds=10))

    def test_below_threshold(self):
        self.assertFalse(self.system.process_detection("cam1", 0.7))

    def test_above_threshold_triggers(self):
        self.assertTrue(self.system.process_detection("cam1", 0.9))

    def test_hysteresis(self):
        t = time.time()
        self.assertTrue(self.system.process_detection("cam1", 0.9, t))
        self.assertFalse(self.system.process_detection("cam1", 0.9, t + 5))
        self.assertTrue(self.system.process_detection("cam1", 0.9, t + 15))

    def test_rate_limit(self):
        t = time.time()
        self.assertTrue(self.system.process_detection("cam1", 0.9, t))
        self.assertTrue(self.system.process_detection("cam1", 0.9, t + 60))
        self.assertFalse(self.system.process_detection("cam1", 0.9, t + 120))

    def test_unknown_camera(self):
        self.assertFalse(self.system.process_detection("cam2", 0.9))

if __name__ == "__main__":
    unittest.main()
