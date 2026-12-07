from dataclasses import dataclass
from typing import Dict, Optional
import time

@dataclass
class CameraConfig:
    confidence_threshold: float = 0.7
    max_alerts_per_hour: int = 10
    hysteresis_duration: int = 300  # seconds

class AlertSystem:
    def __init__(self):
        self.camera_configs: Dict[str, CameraConfig] = {}
        self.alert_counts: Dict[str, list] = {}  # camera_id -> list of timestamps
        self.last_alert_time: Dict[str, float] = {}  # for hysteresis
        self.alerts_triggered: list = []

    def configure_camera(self, camera_id: str, config: CameraConfig):
        self.camera_configs[camera_id] = config
        self.alert_counts[camera_id] = []
        self.last_alert_time[camera_id] = 0

    def process_detection(self, camera_id: str, confidence: float, timestamp: Optional[float] = None) -> bool:
        if timestamp is None:
            timestamp = time.time()
        
        if camera_id not in self.camera_configs:
            return False
        
        config = self.camera_configs[camera_id]
        
        # Confidence threshold check
        if confidence < config.confidence_threshold:
            return False
        
        # Per-camera limit check (sliding window of 1 hour)
        hour_ago = timestamp - 3600
        self.alert_counts[camera_id] = [t for t in self.alert_counts[camera_id] if t > hour_ago]
        if len(self.alert_counts[camera_id]) >= config.max_alerts_per_hour:
            return False
        
        # Hysteresis check
        if timestamp - self.last_alert_time[camera_id] < config.hysteresis_duration:
            return False
        
        # Trigger alert
        self.alert_counts[camera_id].append(timestamp)
        self.last_alert_time[camera_id] = timestamp
        self.alerts_triggered.append({
            'camera_id': camera_id,
            'confidence': confidence,
            'timestamp': timestamp
        })
        return True

    def get_alerts(self):
        return self.alerts_triggered