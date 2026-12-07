import json
import time
import urllib.request

class CameraAnomalyDetector:
    def __init__(
        self,
        confidence_threshold=0.75,
        per_camera_limit=10,
        hysteresis_window=3,
        slack_webhook_url=None,
        slack_notifier=None,
    ):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limit = per_camera_limit
        self.hysteresis_window = hysteresis_window
        self.slack_webhook_url = slack_webhook_url
        self.slack_notifier = slack_notifier
        self.camera_states = {}  # camera_id -> {'count': int, 'recent_confidences': list}

    def process_event(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        
        if camera_id not in self.camera_states:
            self.camera_states[camera_id] = {'count': 0, 'recent_confidences': []}
        
        state = self.camera_states[camera_id]
        
        # Apply confidence threshold
        if confidence < self.confidence_threshold:
            state['recent_confidences'] = []
            return False
        
        # Hysteresis: require consecutive high confidence
        state['recent_confidences'].append(confidence)
        if len(state['recent_confidences']) > self.hysteresis_window:
            state['recent_confidences'].pop(0)
        
        if len(state['recent_confidences']) < self.hysteresis_window or min(state['recent_confidences']) < self.confidence_threshold:
            return False
        
        # Per-camera limit
        if state['count'] >= self.per_camera_limit:
            return False
        
        state['count'] += 1
        self._notify_slack(camera_id, confidence, timestamp, state['count'])
        state['recent_confidences'] = []  # reset after alert
        return True

    def get_stats(self):
        return {cam: {'alerts': s['count']} for cam, s in self.camera_states.items()}

    def _notify_slack(self, camera_id, confidence, timestamp, total_alerts):
        payload = {
            "text": (
                f"Camera anomaly alert on {camera_id}: "
                f"confidence={confidence:.2f} threshold={self.confidence_threshold:.2f} "
                f"total_alerts={total_alerts}"
            )
        }

        if self.slack_notifier is not None:
            self.slack_notifier(payload)
            return

        if not self.slack_webhook_url:
            return

        request = urllib.request.Request(
            self.slack_webhook_url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request) as response:
            if response.status >= 400:
                raise RuntimeError(f"Slack webhook failed with status {response.status}")
