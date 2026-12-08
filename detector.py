import time

class CameraAnomalyDetector:
    def __init__(
        self,
        confidence_threshold=0.75,
        per_camera_limit=10,
        per_camera_limits=None,
        hysteresis_ratio=0.9,
    ):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limit = per_camera_limit
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis_ratio = hysteresis_ratio
        self.camera_states = {}  # camera_id -> {'count': int, 'alert_active': bool}

    def _camera_limit(self, camera_id):
        return self.per_camera_limits.get(camera_id, self.per_camera_limit)

    def _reset_limit(self, limit):
        return limit * self.hysteresis_ratio

    def process_event(self, camera_id, occupancy_count, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()

        if camera_id not in self.camera_states:
            self.camera_states[camera_id] = {'count': 0, 'alert_active': False}

        state = self.camera_states[camera_id]
        limit = self._camera_limit(camera_id)

        # Ignore low-confidence events entirely.
        if confidence < self.confidence_threshold:
            return False

        # Hysteresis: once an alert is active, we do not re-trigger until the
        # occupancy drops to 90% of the limit (configurable via hysteresis_ratio).
        if state['alert_active']:
            if occupancy_count <= self._reset_limit(limit):
                state['alert_active'] = False
            return False

        if occupancy_count < limit:
            return False

        state['count'] += 1
        state['alert_active'] = True
        state['last_triggered_at'] = timestamp
        return True

    def get_stats(self):
        return {
            cam: {
                'alerts': s['count'],
                'limit': self._camera_limit(cam),
                'alert_active': s['alert_active'],
            }
            for cam, s in self.camera_states.items()
        }