import time
from collections import defaultdict

class DetectionFilter:
    def __init__(self, confidence_threshold=0.8, per_camera_limits=None, hysteresis=2):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}  # e.g. {'cam1': 5}
        self.hysteresis = hysteresis  # number of consecutive detections needed
        self.camera_states = defaultdict(lambda: {'count': 0, 'last_trigger': 0})

    def process_detection(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        
        if confidence < self.confidence_threshold:
            self.camera_states[camera_id]['count'] = 0
            return False
        
        limit = self.per_camera_limits.get(camera_id, float('inf'))
        state = self.camera_states[camera_id]
        
        state['count'] += 1
        
        if state['count'] >= self.hysteresis and state['last_trigger'] < timestamp - 60:  # cooldown 60s
            if state['count'] <= limit:  # simplistic limit check
                state['last_trigger'] = timestamp
                return True
        return False

# Example usage
if __name__ == "__main__":
    filter = DetectionFilter(confidence_threshold=0.85, per_camera_limits={'front': 3}, hysteresis=3)
    print(filter.process_detection('front', 0.9))  # should build up
