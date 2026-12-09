#!/usr/bin/env python3
"""
AC-2 Prototype: Detection system with confidence threshold, per-camera limits, hysteresis.
Includes unit tests.
"""

import time
from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Detection:
    camera_id: str
    confidence: float
    timestamp: float


class AlertSystem:
    def __init__(self, confidence_threshold: float = 0.8, max_alerts_per_camera: int = 3, window_seconds: int = 300, hysteresis_seconds: int = 10):
        self.confidence_threshold = confidence_threshold
        self.max_alerts_per_camera = max_alerts_per_camera
        self.window_seconds = window_seconds
        self.hysteresis_seconds = hysteresis_seconds
        self.alert_counts: Dict[str, List[float]] = {}
        self.last_alert_time: Dict[str, float] = {}
        self.alerts_sent: List[str] = []

    def should_alert(self, detection: Detection) -> bool:
        if detection.confidence < self.confidence_threshold:
            return False

        now = detection.timestamp
        cam = detection.camera_id

        # Hysteresis: ignore if recently alerted
        if cam in self.last_alert_time and (now - self.last_alert_time[cam]) < self.hysteresis_seconds:
            return False

        # Per-camera limits
        if cam not in self.alert_counts:
            self.alert_counts[cam] = []
        self.alert_counts[cam] = [t for t in self.alert_counts[cam] if now - t < self.window_seconds]
        if len(self.alert_counts[cam]) >= self.max_alerts_per_camera:
            return False

        # Trigger alert
        self.alert_counts[cam].append(now)
        self.last_alert_time[cam] = now
        self.alerts_sent.append(f"Alert for {cam} at {now} (conf={detection.confidence})")
        return True


# Simple tests
def test_confidence_threshold():
    system = AlertSystem(confidence_threshold=0.8)
    det = Detection("cam1", 0.7, time.time())
    assert not system.should_alert(det)
    det.confidence = 0.9
    assert system.should_alert(det)


def test_per_camera_limits():
    system = AlertSystem(max_alerts_per_camera=2, window_seconds=60)
    now = time.time()
    for i in range(3):
        det = Detection("cam1", 0.9, now + i)
        if i < 2:
            assert system.should_alert(det)
        else:
            assert not system.should_alert(det)


def test_hysteresis():
    system = AlertSystem(hysteresis_seconds=10)
    now = time.time()
    det1 = Detection("cam1", 0.9, now)
    det2 = Detection("cam1", 0.9, now + 5)
    assert system.should_alert(det1)
    assert not system.should_alert(det2)


if __name__ == "__main__":
    test_confidence_threshold()
    test_per_camera_limits()
    test_hysteresis()
    print("All tests passed!")
    print("Alerts sent:", AlertSystem().alerts_sent)  # placeholder