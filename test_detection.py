import unittest
from detection import DetectionSystem

class TestDetectionSystem(unittest.TestCase):
    def test_confidence_threshold(self):
        ds = DetectionSystem(confidence_threshold=0.8)
        self.assertFalse(ds.process_detection('cam1', 0.7)[0])

    def test_hysteresis(self):
        ds = DetectionSystem(hysteresis=2)
        self.assertFalse(ds.process_detection('cam1', 0.9)[0])
        self.assertTrue(ds.process_detection('cam1', 0.9)[0])

    def test_per_camera_limit(self):
        ds = DetectionSystem(per_camera_limits={'cam1': 1})
        self.assertTrue(ds.process_detection('cam1', 0.9)[0])
        self.assertFalse(ds.process_detection('cam1', 0.9)[0])

if __name__ == '__main__':
    unittest.main()