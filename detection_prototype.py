#!/usr/bin/env python3
"""
AC-2: Updated prototype for camera detection alerts.
- Global confidence threshold (default 0.75)
- Per-camera limits (max alerts per hour)
- Hysteresis (cooldown after alert to prevent spam)
- Unit tests included
"""

import time
from collections import defaultdict
from typing import Dict, List, Optional


class DetectionPrototype:
    def __init__(
        self,
        confidence_threshold: float = 0.75,
        per_camera_limits: Optional[Dict[str, int]] = None,
        hysteresis_seconds: int = 300,
    ):
        self.confidence_threshold = confidence_threshold
        self.per_camera_limits = per_camera_limits or {}
        self.hysteresis_seconds = hysteresis_seconds
        self.alert_history: Dict[str, List[float]] = defaultdict(list)
        self.last_alert_time: Dict[str, float] = {}

    def should_alert(self, camera_id: str, confidence: float, current_time: Optional[float] = None) -> bool:
        if current_time is None:
            current_time = time.time()

        if confidence < self.confidence_threshold:
            return False

        # Hysteresis check
        if camera_id in self.last_alert_time:
            if current_time - self.last_alert_time[camera_id] < self.hysteresis_seconds:
                return False

        # Per-camera limit check (alerts in last hour)
        hour_ago = current_time - 3600
        recent_alerts = [t for t in self.alert_history[camera_id] if t > hour_ago]
        limit = self.per_camera_limits.get(camera_id, 10)  # default 10
        if len(recent_alerts) >= limit:
            return False

        # Trigger alert
        self.alert_history[camera_id].append(current_time)
        self.last_alert_time[camera_id] = current_time
        return True

    def get_alert_count(self, camera_id: str, window_seconds: int = 3600) -> int:
        current_time = time.time()
        cutoff = current_time - window_seconds
        return len([t for t in self.alert_history[camera_id] if t > cutoff])


# Simple tests
def test_confidence_threshold():
    proto = DetectionPrototype(confidence_threshold=0.8)
    assert not proto.should_alert("cam1", 0.7)
    assert proto.should_alert("cam1", 0.85)
    print("✓ Confidence threshold test passed")


def test_per_camera_limits():
    proto = DetectionPrototype(per_camera_limits={"cam1": 2})
    assert proto.should_alert("cam1", 0.9)
    assert proto.should_alert("cam1", 0.9)
    assert not proto.should_alert("cam1", 0.9)  # limit reached
    print("✓ Per-camera limits test passed")


def test_hysteresis():
    proto = DetectionPrototype(hysteresis_seconds=10)
    assert proto.should_alert("cam1", 0.9, current_time=100)
    assert not proto.should_alert("cam1", 0.9, current_time=105)
    assert proto.should_alert("cam1", 0.9, current_time=115)
    print("✓ Hysteresis test passed")


def test_combined():
    proto = DetectionPrototype(
        confidence_threshold=0.8,
        per_camera_limits={"cam1": 1},
        hysteresis_seconds=60,
    )
    assert proto.should_alert("cam1", 0.9, current_time=1000)
    assert not proto.should_alert("cam1", 0.7, current_time=1005)
    assert not proto.should_alert("cam1", 0.9, current_time=1010)
    print("✓ Combined features test passed")


if __name__ == "__main__":
    test_confidence_threshold()
    test_per_camera_limits()
    test_hysteresis()
    test_combined()
    print("\nAll tests passed!")