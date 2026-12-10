import time

class DetectionSystem:
    def __init__(self, confidence_threshold=0.8, per_camera_limits=None, hysteresis=0.1):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis = hysteresis
        self.camera_states = {}  # camera_id: {'last_trigger': bool, 'count': int}

    def process_detection(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        
        if confidence < self.confidence_threshold:
            return False, "Below confidence threshold"
        
        limit = self.per_camera_limits.get(camera_id, float('inf'))
        state = self.camera_states.get(camera_id, {'last_trigger': False, 'count': 0})
        
        # Hysteresis logic: only trigger if not recently triggered or count allows
        if state['last_trigger']:
            if state['count'] >= limit:
                return False, "Per-camera limit reached"
            # Hysteresis: require higher confidence to re-trigger
            if confidence < self.confidence_threshold + self.hysteresis:
                return False, "Hysteresis preventing re-trigger"
        
        state['last_trigger'] = True
        state['count'] += 1
        self.camera_states[camera_id] = state
        return True, "Alert triggered"

    def reset_camera(self, camera_id):
        if camera_id in self.camera_states:
            self.camera_states[camera_id]['last_trigger'] = False
            self.camera_states[camera_id]['count'] = 0

# Example usage
if __name__ == "__main__":
    system = DetectionSystem(confidence_threshold=0.75, per_camera_limits={'cam1': 3}, hysteresis=0.05)
    print(system.process_detection('cam1', 0.8))
    print(system.process_detection('cam1', 0.82))
