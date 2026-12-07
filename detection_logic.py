#!/usr/bin/env python3
"""
CAM-482 Prototype: Camera detection with confidence threshold, per-camera limits, hysteresis.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Dict, List, Optional

@dataclass
class Detection:
    camera_id: str
    object_type: str
    confidence: float
    timestamp: datetime

class AlertSystem:
    def __init__(self, confidence_threshold: float = 0.8, cooldown_minutes: int = 5):
        self.confidence_threshold = confidence_threshold
        self.cooldown_minutes = cooldown_minutes
        self.camera_limits: Dict[str, int] = {}  # max alerts per camera per hour, default unlimited
        self.alert_history: Dict[str, List[datetime]] = {}
        self.last_alert: Dict[str, datetime] = {}  # for hysteresis per camera

    def set_per_camera_limit(self, camera_id: str, max_alerts_per_hour: int):
        self.camera_limits[camera_id] = max_alerts_per_hour

    def should_alert(self, detection: Detection) -> bool:
        if detection.confidence < self.confidence_threshold:
            return False

        camera_id = detection.camera_id
        now = detection.timestamp

        # Hysteresis: check cooldown
        if camera_id in self.last_alert:
            if now - self.last_alert[camera_id] < timedelta(minutes=self.cooldown_minutes):
                return False

        # Per-camera limits
        if camera_id in self.camera_limits:
            max_alerts = self.camera_limits[camera_id]
            hour_ago = now - timedelta(hours=1)
            recent_alerts = [t for t in self.alert_history.get(camera_id, []) if t > hour_ago]
            if len(recent_alerts) >= max_alerts:
                return False

        return True

    def trigger_alert(self, detection: Detection) -> Optional[str]:
        if not self.should_alert(detection):
            return None

        camera_id = detection.camera_id
        now = detection.timestamp

        # Record alert
        if camera_id not in self.alert_history:
            self.alert_history[camera_id] = []
        self.alert_history[camera_id].append(now)
        self.last_alert[camera_id] = now

        return f"Alert: {detection.object_type} detected on {camera_id} (conf: {detection.confidence:.2f})"

# Example usage
if __name__ == "__main__":
    system = AlertSystem(confidence_threshold=0.75, cooldown_minutes=10)
    system.set_per_camera_limit("cam-01", 3)
    det = Detection("cam-01", "person", 0.85, datetime.now())
    print(system.trigger_alert(det))