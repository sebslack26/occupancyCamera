import unittest
from detector import CameraAnomalyDetector

class TestCameraAnomalyDetector(unittest.TestCase):
    def test_confidence_threshold(self):
        det = CameraAnomalyDetector(confidence_threshold=0.8)
        self.assertFalse(det.process_event('cam1', 0.7))
        self.assertTrue(det.process_event('cam1', 0.85))

    def test_per_camera_limit(self):
        det = CameraAnomalyDetector(per_camera_limit=2, hysteresis_window=1)
        self.assertTrue(det.process_event('cam1', 0.9))
        self.assertTrue(det.process_event('cam1', 0.9))
        self.assertFalse(det.process_event('cam1', 0.9))

    def test_hysteresis(self):
        det = CameraAnomalyDetector(hysteresis_window=3, confidence_threshold=0.8)
        self.assertFalse(det.process_event('cam1', 0.85))
        self.assertFalse(det.process_event('cam1', 0.85))
        self.assertTrue(det.process_event('cam1', 0.85))

    def test_stats(self):
        det = CameraAnomalyDetector(hysteresis_window=1)
        det.process_event('cam1', 0.9)
        self.assertEqual(det.get_stats()['cam1']['alerts'], 1)