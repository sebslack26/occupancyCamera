import unittest
import time
from prototype import AlertSystem, CameraConfig

class TestAlertSystem(unittest.TestCase):
    def setUp(self):
        self.system = AlertSystem()
        self.system.configure_camera('cam1', CameraConfig(
            confidence_threshold=0.8,
            max_alerts_per_hour=5,
            hysteresis_duration=60
        ))

    def test_confidence_threshold(self):
        self.assertFalse(self.system.process_detection('cam1', 0.7))
        self.assertTrue(self.system.process_detection('cam1', 0.85))

    def test_per_camera_limit(self):
        for i in range(5):
            self.assertTrue(self.system.process_detection('cam1', 0.9, time.time() + i))
        self.assertFalse(self.system.process_detection('cam1', 0.9, time.time() + 10))

    def test_hysteresis(self):
        ts = time.time()
        self.assertTrue(self.system.process_detection('cam1', 0.9, ts))
        self.assertFalse(self.system.process_detection('cam1', 0.9, ts + 30))
        self.assertTrue(self.system.process_detection('cam1', 0.9, ts + 70))

    def test_multiple_cameras(self):
        self.system.configure_camera('cam2', CameraConfig())
        self.assertTrue(self.system.process_detection('cam2', 0.9))

if __name__ == '__main__':
    unittest.main()