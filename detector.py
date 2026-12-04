import time

class ZoneConfig:
    def __init__(self, limit, confidence_threshold=0.5):
        self.limit = limit
        self.confidence_threshold = confidence_threshold

class AlertManager:
    def __init__(self, debounce_seconds=60):
        self.debounce_seconds = debounce_seconds
        self.last_alert_time = {}
        self.alert_active = {}

    def should_alert(self, zone_id, count, config, timestamp=None):
        if timestamp is None:
            timestamp = time.time()
        # Filter low-confidence detections (low-light fix)
        if isinstance(count, (list, tuple)):
            effective_count = sum(1 for det in count if det >= config.confidence_threshold)
        else:
            effective_count = count
        if effective_count > config.limit:
            if zone_id not in self.last_alert_time or timestamp - self.last_alert_time.get(zone_id, 0) > self.debounce_seconds:
                self.last_alert_time[zone_id] = timestamp
                self.alert_active[zone_id] = True
                return True
        elif self.alert_active.get(zone_id, False) and effective_count < 0.9 * config.limit:
            self.alert_active[zone_id] = False
            return False  # clear alert (hysteresis)
        return False

# Unit tests for low-light case
def test_low_light_low_confidence():
    config = ZoneConfig(limit=10, confidence_threshold=0.5)
    manager = AlertManager()
    # Low confidence detections ignored
    low_conf_dets = [0.3, 0.4, 0.6, 0.7]  # only 2 >= 0.5
    assert not manager.should_alert("zone1", low_conf_dets, config)
    print("Low-light test passed")