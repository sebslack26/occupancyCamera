#/usr/bin/env python3
"""AC-2 Prototype: Alert logic with confidence threshold, per-camera limits, and hysteresis."""

from dataclasses import dataclass, field
from typing import Dict
import time

@dataclass
class CameraConfig:
    limit: int = 5
    hysteresis_on: float = 0.8  # seconds to stay "on" after trigger
    hysteresis_off: float = 5.0  # cooldown before re-trigger

@dataclass
class AlertState:
    last_trigger: float = 0.0
    is_active: bool = False

class AlertPrototype:
    def __init__(self, global_conf_threshold: float = 0.75, camera_configs: Dict[str, CameraConfig] = None):
        self.global_conf_threshold = global_conf_threshold
        self.camera_configs = camera_configs or {}
        self.states: Dict[str, AlertState] = {}

    def _get_state(self, camera_id: str) -> AlertState:
        if camera_id not in self.states:
            self.states[camera_id] = AlertState()
        return self.states[camera_id]

    def should_alert(self, camera_id: str, confidence: float, current_count: int) -> bool:
        if confidence < self.global_conf_threshold:
            return False

        config = self.camera_configs.get(camera_id, CameraConfig())
        state = self._get_state(camera_id)
        now = time.time()

        if current_count > config.limit:
            return False

        if state.is_active:
            if now - state.last_trigger < config.hysteresis_on:
                return False
            state.is_active = False

        if now - state.last_trigger < config.hysteresis_off:
            return False

        state.last_trigger = now
        state.is_active = True
        return True

if __name__ == "__main__":
    proto = AlertPrototype(
        global_conf_threshold=0.8,
        camera_configs={
            "cam-01": CameraConfig(limit=3, hysteresis_on=1.0, hysteresis_off=10.0),
            "cam-02": CameraConfig(limit=10)
        }
    )
    print(proto.should_alert("cam-01", 0.85, 2))  # True
    print(proto.should_alert("cam-01", 0.85, 2))  # False (hysteresis)