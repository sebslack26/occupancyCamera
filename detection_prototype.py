#!/usr/bin/env python3
"""
AC-2 Prototype: Object detection with confidence threshold, per-camera limits, hysteresis.
"""

from dataclasses import dataclass, field
from typing import Dict, List
import time

@dataclass
class CameraConfig:
    camera_id: str
    max_detections_per_hour: int = 10
    hysteresis_seconds: int = 300  # 5 min cooldown after alert

@dataclass
class DetectionSystem:
    confidence_threshold: float = 0.75
    cameras: Dict[str, CameraConfig] = field(default_factory=dict)
    detection_counts: Dict[str, List[float]] = field(default_factory=dict)  # camera_id -> [timestamps]
    last_alert_times: Dict[str, float] = field(default_factory=dict)

    def add_camera(self, config: CameraConfig):
        self.cameras[config.camera_id] = config
        self.detection_counts[config.camera_id] = []
        self.last_alert_times[config.camera_id] = 0

    def process_detection(self, camera_id: str, confidence: float, timestamp: float = None) -> bool:
        if timestamp is None:
            timestamp = time.time()
        if camera_id not in self.cameras:
            return False
        if confidence < self.confidence_threshold:
            return False

        config = self.cameras[camera_id]
        counts = self.detection_counts[camera_id]

        # Hysteresis: skip if within cooldown
        if timestamp - self.last_alert_times[camera_id] < config.hysteresis_seconds:
            return False

        # Per-camera rate limit (sliding window 1 hour)
        hour_ago = timestamp - 3600
        counts = [t for t in counts if t > hour_ago]
        if len(counts) >= config.max_detections_per_hour:
            return False

        counts.append(timestamp)
        self.detection_counts[camera_id] = counts
        self.last_alert_times[camera_id] = timestamp
        return True  # Alert triggered

    def get_status(self, camera_id: str) -> str:
        if camera_id not in self.cameras:
            return "unknown"
        return f"detections: {len(self.detection_counts[camera_id])}, last_alert: {self.last_alert_times[camera_id]}"
