import unittest
from detection_prototype import DetectionSystem

class TestDetectionSystem(unittest.TestCase):
    def test_confidence_threshold(self):
        system = DetectionSystem(confidence_threshold=0.8)
        triggered, msg = system.process_detection('cam1', 0.7)
        self.assertFalse(triggered)
        self.assertIn("Below confidence threshold", msg)

    def test_per_camera_limit(self):
        system = DetectionSystem(confidence_threshold=0.8, per_camera_limits={'cam1': 2})
        system.process_detection('cam1', 0.9)
        system.process_detection('cam1', 0.9)
        triggered, msg = system.process_detection('cam1', 0.9)
        self.assertFalse(triggered)
        self.assertIn("Per-camera limit reached", msg)

    def test_hysteresis(self):
        system = DetectionSystem(confidence_threshold=0.8, hysteresis=0.1)
        system.process_detection('cam1', 0.85)
        triggered, msg = system.process_detection('cam1', 0.82)
        self.assertFalse(triggered)
        self.assertIn("Hysteresis preventing re-trigger", msg)

if __name__ == '__main__':
    unittest.main()
