#/usr/bin/env python3
"""Tests for AC-2 prototype."""

import unittest
import time
from prototype import AlertPrototype, CameraConfig

class TestAlertPrototype(unittest.TestCase):
    def test_confidence_threshold(self):
        proto = AlertPrototype(global_conf_threshold=0.8)
        self.assertFalse(proto.should_alert("cam-01", 0.7, 0))
        self.assertTrue(proto.should_alert("cam-01", 0.85, 0))

    def test_per_camera_limit(self):
        config = {"cam-01": CameraConfig(limit=2)}
        proto = AlertPrototype(camera_configs=config)
        self.assertTrue(proto.should_alert("cam-01", 0.9, 1))
        self.assertFalse(proto.should_alert("cam-01", 0.9, 3))

    def test_hysteresis(self):
        proto = AlertPrototype(global_conf_threshold=0.5)
        self.assertTrue(proto.should_alert("cam-01", 0.9, 0))
        self.assertFalse(proto.should_alert("cam-01", 0.9, 0))  # within off hysteresis

    def test_custom_hysteresis(self):
        config = {"cam-01": CameraConfig(hysteresis_off=0.1)}
        proto = AlertPrototype(camera_configs=config)
        self.assertTrue(proto.should_alert("cam-01", 0.9, 0))
        time.sleep(0.2)
        self.assertTrue(proto.should_alert("cam-01", 0.9, 0))

if __name__ == "__main__":
    unittest.main()