import pytest
from datetime import datetime, timedelta
from detection import DetectionProcessor

def test_below_threshold():
    p = DetectionProcessor(confidence_threshold=0.8)
    assert p.process_detection("cam1", 0.7) is None

def test_above_threshold():
    p = DetectionProcessor()
    result = p.process_detection("cam1", 0.9)
    assert result is not None
    assert result["confidence"] == 0.9

def test_per_camera_limit():
    p = DetectionProcessor(max_per_camera=2, hysteresis_minutes=60)
    ts = datetime.now()
    assert p.process_detection("cam1", 0.9, ts) is not None
    assert p.process_detection("cam1", 0.9, ts + timedelta(seconds=1)) is not None
    assert p.process_detection("cam1", 0.9, ts + timedelta(seconds=2)) is None

def test_hysteresis():
    p = DetectionProcessor(max_per_camera=1, hysteresis_minutes=5)
    ts = datetime.now()
    assert p.process_detection("cam1", 0.9, ts) is not None
    assert p.process_detection("cam1", 0.9, ts + timedelta(minutes=3)) is None
    assert p.process_detection("cam1", 0.9, ts + timedelta(minutes=6)) is not None