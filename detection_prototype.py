# detection_prototype.py
# Updated prototype with confidence threshold, per-camera limits, hysteresis

class DetectionSystem:
    def __init__(self, confidence_threshold=0.8, per_camera_limits=None, hysteresis=2):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis = hysteresis  # consecutive detections needed
        self.camera_states = {}  # camera_id: {'count': int, 'alerted': bool}

    def process_detection(self, camera_id, confidence, object_type):
        if confidence < self.confidence_threshold:
            return False, "Below confidence threshold"

        limit = self.per_camera_limits.get(camera_id, float('inf'))
        state = self.camera_states.setdefault(camera_id, {'count': 0, 'alerted': False})

        if state['alerted']:
            return False, "Already alerted (hysteresis cooldown)"

        state['count'] += 1
        if state['count'] >= self.hysteresis and state['count'] <= limit:
            state['alerted'] = True
            return True, f"Alert triggered for {object_type} on {camera_id}"
        return False, "Hysteresis not met or limit exceeded"

    def reset_camera(self, camera_id):
        if camera_id in self.camera_states:
            self.camera_states[camera_id] = {'count': 0, 'alerted': False}

# Tests
import unittest

class TestDetectionSystem(unittest.TestCase):
    def test_confidence_threshold(self):
        ds = DetectionSystem(confidence_threshold=0.9)
        triggered, msg = ds.process_detection('cam1', 0.85, 'person')
        self.assertFalse(triggered)

    def test_hysteresis(self):
        ds = DetectionSystem(hysteresis=2)
        ds.process_detection('cam1', 0.95, 'person')
        triggered, _ = ds.process_detection('cam1', 0.95, 'person')
        self.assertTrue(triggered)

    def test_per_camera_limit(self):
        ds = DetectionSystem(per_camera_limits={'cam1': 1}, hysteresis=1)
        triggered, _ = ds.process_detection('cam1', 0.95, 'person')
        self.assertTrue(triggered)
        triggered, _ = ds.process_detection('cam1', 0.95, 'person')
        self.assertFalse(triggered)

if __name__ == '__main__':
    unittest.main()