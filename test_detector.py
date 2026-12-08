import unittest
from detector import CameraAnomalyDetector

class TestCameraAnomalyDetector(unittest.TestCase):
    def test_confidence_threshold_ignores_low_confidence(self):
        det = CameraAnomalyDetector(confidence_threshold=0.8)
        self.assertFalse(det.process_event('cam1', occupancy_count=20, confidence=0.7))
        self.assertEqual(det.get_stats()['cam1']['alerts'], 0)

    def test_per_camera_limit_override(self):
        det = CameraAnomalyDetector(per_camera_limit=10, per_camera_limits={'camA': 5})
        self.assertTrue(det.process_event('camA', occupancy_count=5, confidence=0.9))
        self.assertFalse(det.process_event('camB', occupancy_count=5, confidence=0.9))

    def test_hysteresis_resets_below_90_percent_limit(self):
        det = CameraAnomalyDetector(per_camera_limit=10, hysteresis_ratio=0.9)
        self.assertTrue(det.process_event('cam1', occupancy_count=10, confidence=0.95))
        self.assertFalse(det.process_event('cam1', occupancy_count=10, confidence=0.95))
        self.assertFalse(det.process_event('cam1', occupancy_count=9, confidence=0.95))
        self.assertTrue(det.process_event('cam1', occupancy_count=10, confidence=0.95))

    def test_stats(self):
        det = CameraAnomalyDetector(per_camera_limit=3)
        det.process_event('cam1', occupancy_count=3, confidence=0.9)
        self.assertEqual(det.get_stats()['cam1']['alerts'], 1)
        self.assertEqual(det.get_stats()['cam1']['limit'], 3)
        self.assertTrue(det.get_stats()['cam1']['alert_active'])