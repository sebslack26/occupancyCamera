import unittest
from datetime import datetime, timedelta
from detection_logic import AlertSystem, Detection

class TestAlertSystem(unittest.TestCase):
    def test_confidence_threshold(self):
        system = AlertSystem(confidence_threshold=0.8)
        det_low = Detection("cam-01", "car", 0.7, datetime.now())
        det_high = Detection("cam-01", "car", 0.9, datetime.now())
        self.assertIsNone(system.trigger_alert(det_low))
        self.assertIsNotNone(system.trigger_alert(det_high))

    def test_hysteresis(self):
        system = AlertSystem(confidence_threshold=0.5, cooldown_minutes=5)
        now = datetime.now()
        det1 = Detection("cam-02", "person", 0.9, now)
        det2 = Detection("cam-02", "person", 0.9, now + timedelta(minutes=2))
        self.assertIsNotNone(system.trigger_alert(det1))
        self.assertIsNone(system.trigger_alert(det2))

    def test_per_camera_limit(self):
        system = AlertSystem(confidence_threshold=0.5)
        system.set_per_camera_limit("cam-03", 2)
        now = datetime.now()
        for i in range(3):
            det = Detection("cam-03", "person", 0.9, now + timedelta(minutes=i*10))
            if i < 2:
                self.assertIsNotNone(system.trigger_alert(det))
            else:
                self.assertIsNone(system.trigger_alert(det))

if __name__ == "__main__":
    unittest.main()