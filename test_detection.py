import unittest
from detection_prototype import DetectionPrototype


class TestDetectionPrototype(unittest.TestCase):
    def test_confidence_threshold(self):
        proto = DetectionPrototype(confidence_threshold=0.7)
        self.assertFalse(proto.process_detection("cam1", 0.6))
        self.assertTrue(proto.process_detection("cam1", 0.8))  # but hysteresis=3 default

    def test_per_camera_limit(self):
        proto = DetectionPrototype(confidence_threshold=0.5, hysteresis=1)
        proto.set_camera_limit("cam1", 2)
        self.assertTrue(proto.process_detection("cam1", 0.9))
        self.assertTrue(proto.process_detection("cam1", 0.9))
        self.assertFalse(proto.process_detection("cam1", 0.9))

    def test_hysteresis(self):
        proto = DetectionPrototype(confidence_threshold=0.5, hysteresis=3)
        self.assertFalse(proto.process_detection("cam1", 0.9))
        self.assertFalse(proto.process_detection("cam1", 0.9))
        self.assertTrue(proto.process_detection("cam1", 0.9))

    def test_reset(self):
        proto = DetectionPrototype(confidence_threshold=0.5, hysteresis=1)
        proto.set_camera_limit("cam1", 1)
        self.assertTrue(proto.process_detection("cam1", 0.9))
        proto.reset_camera("cam1")
        self.assertTrue(proto.process_detection("cam1", 0.9))


if __name__ == "__main__":
    unittest.main()
