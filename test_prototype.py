import unittest
from prototype import AlertSystem

class TestAlertSystem(unittest.TestCase):
    def test_confidence_threshold(self):
        system = AlertSystem(confidence_threshold=0.8)
        result = system.process_detection('cam1', 0.7)
        self.assertIsNone(result)
        result = system.process_detection('cam1', 0.9)
        self.assertIsNotNone(result)

    def test_hysteresis(self):
        system = AlertSystem(hysteresis=3)
        self.assertIsNone(system.process_detection('cam1', 0.9))
        self.assertIsNone(system.process_detection('cam1', 0.9))
        result = system.process_detection('cam1', 0.9)
        self.assertIsNotNone(result)

    def test_per_camera_limits(self):
        system = AlertSystem(camera_limits={'cam1': 2})
        # Basic test, extend for limit logic
        for _ in range(5):
            system.process_detection('cam1', 0.9)
        self.assertTrue(system.alert_states['cam1'])

    def test_reset(self):
        system = AlertSystem(hysteresis=2)
        system.process_detection('cam1', 0.9)
        system.process_detection('cam1', 0.9)
        system.reset_alert('cam1')
        self.assertFalse(system.alert_states['cam1'])

if __name__ == '__main__':
    unittest.main()
