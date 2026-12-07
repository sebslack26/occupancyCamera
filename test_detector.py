import unittest
from detector import CameraAnomalyDetector

class TestCameraAnomalyDetector(unittest.TestCase):
    def test_confidence_threshold(self):
        det = CameraAnomalyDetector(confidence_threshold=0.8, hysteresis_window=1)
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

    def test_slack_notification_sent(self):
        events = []
        det = CameraAnomalyDetector(hysteresis_window=1, slack_notifier=events.append)

        self.assertTrue(det.process_event('cam1', 0.9, timestamp=123.0))
        self.assertEqual(len(events), 1)
        self.assertIn('cam1', events[0]['text'])

    def test_slack_notification_not_sent_when_not_alerting(self):
        events = []
        det = CameraAnomalyDetector(
            confidence_threshold=0.95,
            hysteresis_window=1,
            slack_notifier=events.append,
        )

        self.assertFalse(det.process_event('cam1', 0.9, timestamp=123.0))
        self.assertEqual(events, [])
