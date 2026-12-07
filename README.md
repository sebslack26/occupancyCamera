# occupancyCamera

`CameraAnomalyDetector` can now send Slack alerts when an anomaly is confirmed.

Use an incoming webhook URL:

```python
from detector import CameraAnomalyDetector

detector = CameraAnomalyDetector(
    confidence_threshold=0.8,
    hysteresis_window=3,
    slack_webhook_url="https://hooks.slack.com/services/...",
)
```

Or pass `slack_notifier` for custom delivery/testing.
