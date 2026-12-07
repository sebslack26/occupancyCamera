import unittest
import time
from detection import DetectionEngine

class TestDetectionEngine(unittest.TestCase):
    def test_confidence_threshold(self):
        engine = DetectionEngine(confidence_threshold=0.8)
        self.assertFalse(engine.should_alert('cam1', 0.7))
        self.assertFalse(engine.should_alert('cam1', 0.79))
        self.assertTrue(engine.should_alert('cam1', 0.85))  # but wait, hysteresis

    def test_hysteresis(self):
        engine = DetectionEngine(confidence_threshold=0.7, hysteresis_window=2)
        t = time.time()
        self.assertFalse(engine.should_alert('cam1', 0.9, t))
        self.assertFalse(engine.should_alert('cam1', 0.9, t+1))
        self.assertTrue(engine.should_alert('cam1', 0.9, t+3))

    def test_per_camera_limits(self):
        engine = DetectionEngine(max_alerts_per_camera=2, cooldown=0, hysteresis_window=0)
        self.assertTrue(engine.should_alert('cam1', 0.9))
        self.assertTrue(engine.should_alert('cam1', 0.9))
        self.assertFalse(engine.should_alert('cam1', 0.9))

    def test_cooldown(self):
        engine = DetectionEngine(cooldown=5, hysteresis_window=0)
        t = time.time()
        self.assertTrue(engine.should_alert('cam1', 0.9, t))
        self.assertFalse(engine.should_alert('cam1', 0.9, t+2))
        self.assertTrue(engine.should_alert('cam1', 0.9, t+6))

if __name__ == '__main__':
    unittest.main()