import time

class DetectionSystem:
    def __init__(self, confidence_threshold=0.8, per_camera_limits=None, hysteresis=2):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis = hysteresis  # number of consecutive detections needed
        self.camera_states = {}  # camera_id: {'count': int, 'alerting': bool}

    def process_detection(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        
        if confidence < self.confidence_threshold:
            return False, "Below confidence threshold"
        
        limit = self.per_camera_limits.get(camera_id, float('inf'))
        if limit <= 0:
            return False, "Camera limit reached"
        
        if camera_id not in self.camera_states:
            self.camera_states[camera_id] = {'count': 0, 'alerting': False}
        
        state = self.camera_states[camera_id]
        
        if not state['alerting']:
            state['count'] += 1
            if state['count'] >= self.hysteresis:
                state['alerting'] = True
                self.per_camera_limits[camera_id] = self.per_camera_limits.get(camera_id, float('inf')) - 1
                return True, "Alert triggered after hysteresis"
            return False, f"Hysteresis count: {state['count']}"
        else:
            return False, "Already alerting"

    def reset_camera(self, camera_id):
        if camera_id in self.camera_states:
            self.camera_states[camera_id]['count'] = 0
            self.camera_states[camera_id]['alerting'] = False