# occupancyCamera

Prototype low-light anomaly detector with:

- confidence thresholding to ignore low-confidence detections
- per-camera occupancy limits (global default + per-camera override)
- hysteresis re-arm at 90% of a camera's limit to reduce alert flapping

## Detector usage

```python
from detector import CameraAnomalyDetector

detector = CameraAnomalyDetector(
    confidence_threshold=0.8,
    per_camera_limit=10,
    per_camera_limits={"cam-03": 12},
    hysteresis_ratio=0.9,
)

should_alert = detector.process_event(
    camera_id="cam-03",
    occupancy_count=13,
    confidence=0.92,
)
```
