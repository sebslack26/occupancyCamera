import time
from collections import defaultdict

class AlertSystem:
    def __init__(self, confidence_threshold=0.75, camera_limits=None, hysteresis=3):
        self.confidence_threshold = confidence_threshold
        self.camera_limits = camera_limits or {}  # e.g. {'cam1': 5}
        self.hysteresis = hysteresis  # consecutive detections needed
        self.detection_counts = defaultdict(int)
        self.alert_states = defaultdict(bool)  # to track if alert is active

    def process_detection(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        
        # Check confidence threshold
        if confidence < self.confidence_threshold:
            self.detection_counts[camera_id] = 0
            return None
        
        # Check per-camera limit (simplified: count in last period, but basic impl)
        if camera_id in self.camera_limits:
            # For demo, assume limit is max consecutive or total; here simple count reset
            pass  # extend as needed
        
        self.detection_counts[camera_id] += 1
        
        # Hysteresis: trigger only after enough consecutive
        if self.detection_counts[camera_id] >= self.hysteresis and not self.alert_states[camera_id]:
            self.alert_states[camera_id] = True
            return {
                'camera_id': camera_id,
                'confidence': confidence,
                'timestamp': timestamp,
                'message': f'Alert triggered for {camera_id} after {self.hysteresis} detections'
            }
        return None

    def reset_alert(self, camera_id):
        self.alert_states[camera_id] = False
        self.detection_counts[camera_id] = 0
