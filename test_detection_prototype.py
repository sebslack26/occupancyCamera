import unittest
import time
from detection_prototype import DetectionProcessor

class TestDetectionProcessor(unittest.TestCase):
    def test_confidence_threshold(self):
        proc = DetectionProcessor(confidence_threshold=0.7)
        self.assertFalse(proc.process_detection("cam1", 0.6))
        self.assertTrue(proc.process_detection("cam1", 0.8))

    def test_per_camera_limits(self):
        proc = DetectionProcessor(max_alerts_per_camera=2, time_window=60)
        self.assertTrue(proc.process_detection("cam1", 0.9))
        self.assertTrue(proc.process_detection("cam1", 0.9))
        self.assertFalse(proc.process_detection("cam1", 0.9))  # limit reached

    def test_hysteresis(self):
        proc = DetectionProcessor(hysteresis_on=0.8, hysteresis_off=0.6, confidence_threshold=0.5)
        self.assertTrue(proc.process_detection("cam1", 0.85))  # on
        self.assertTrue(proc.process_detection("cam1", 0.7))   # still on (above off)
        self.assertFalse(proc.process_detection("cam1", 0.55)) # off
        self.assertFalse(proc.process_detection("cam1", 0.75)) # not back on yet

if __name__ == "__main__":
    unittest.main()