#/usr/bin/env python3
"""AC-2 Detection Prototype with confidence threshold, per-camera limits, hysteresis."""

from collections import defaultdict
from datetime import datetime, timedelta
import time

class DetectionProcessor:
    def __init__(self, confidence_threshold=0.8, max_per_camera=3, hysteresis_minutes=5):
        self.confidence_threshold = confidence_threshold
        self.max_per_camera = max_per_camera
        self.hysteresis_minutes = hysteresis_minutes
        self.camera_alerts = defaultdict(list)  # camera_id -> list of alert timestamps

    def process_detection(self, camera_id, confidence, timestamp=None):
        if timestamp is None:
            timestamp = datetime.now()

        if confidence < self.confidence_threshold:
            return None  # below threshold

        alerts = self.camera_alerts[camera_id]
        # Remove old alerts outside hysteresis window
        cutoff = timestamp - timedelta(minutes=self.hysteresis_minutes)
        alerts[:] = [t for t in alerts if t > cutoff]

        if len(alerts) >= self.max_per_camera:
            return None  # per-camera limit reached

        alerts.append(timestamp)
        return {
            "camera_id": camera_id,
            "confidence": confidence,
            "timestamp": timestamp.isoformat(),
            "alert_count": len(alerts)
        }

if __name__ == "__main__":
    processor = DetectionProcessor()
    print(processor.process_detection("cam1", 0.9))
    print(processor.process_detection("cam1", 0.7))