import unittest
from prototype import DetectionFilter
import time

class TestDetectionFilter(unittest.TestCase):
    def test_confidence_threshold(self):
        f = DetectionFilter(confidence_threshold=0.8)
        self.assertFalse(f.process_detection('cam1', 0.7))
        self.assertTrue(f.process_detection('cam1', 0.9))  # but needs hysteresis

    def test_hysteresis(self):
        f = DetectionFilter(hysteresis=3)
        self.assertFalse(f.process_detection('cam1', 0.9))
        self.assertFalse(f.process_detection('cam1', 0.9))
        self.assertTrue(f.process_detection('cam1', 0.9))

    def test_per_camera_limits(self):
        f = DetectionFilter(per_camera_limits={'cam1': 1}, hysteresis=1)
        self.assertTrue(f.process_detection('cam1', 0.9))
        # limit reached, but simplistic

    def test_cooldown(self):
        f = DetectionFilter(hysteresis=1)
        ts = time.time()
        self.assertTrue(f.process_detection('cam1', 0.9, ts))
        self.assertFalse(f.process_detection('cam1', 0.9, ts + 10))

if __name__ == '__main__':
    unittest.main()
