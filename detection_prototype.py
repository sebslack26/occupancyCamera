import time
from typing import Dict, List

class DetectionPrototype:
    def __init__(self, confidence_threshold: float = 0.8, per_camera_limits: Dict[str, int] = None, hysteresis: float = 0.1):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis = hysteresis
        self.camera_states = {}  # camera_id -> {'last_conf': float, 'count': int, 'alert_active': bool}

    def process_detection(self, camera_id: str, confidence: float, timestamp: float = None) -> bool:
        if timestamp is None:
            timestamp = time.time()
        
        if camera_id not in self.camera_states:
            self.camera_states[camera_id] = {'last_conf': 0.0, 'count': 0, 'alert_active': False}
        
        state = self.camera_states[camera_id]
        
        # Apply confidence threshold
        if confidence < self.confidence_threshold:
            state['last_conf'] = confidence
            return False
        
        # Hysteresis: only trigger if above threshold + hysteresis or if already active
        effective_threshold = self.confidence_threshold
        if state['alert_active']:
            effective_threshold -= self.hysteresis
        
        if confidence < effective_threshold:
            state['last_conf'] = confidence
            return False
        
        # Per-camera limits
        limit = self.per_camera_limits.get(camera_id, 5)
        if state['count'] >= limit:
            return False
        
        # Trigger alert
        state['alert_active'] = True
        state['count'] += 1
        state['last_conf'] = confidence
        return True

    def reset_camera(self, camera_id: str):
        if camera_id in self.camera_states:
            self.camera_states[camera_id]['alert_active'] = False
            self.camera_states[camera_id]['count'] = 0

# Example usage
if __name__ == "__main__":
    proto = DetectionPrototype(confidence_threshold=0.75, per_camera_limits={'cam1': 3}, hysteresis=0.05)
    print(proto.process_detection('cam1', 0.8))  # True
    print(proto.process_detection('cam1', 0.7))  # False due to hysteresis