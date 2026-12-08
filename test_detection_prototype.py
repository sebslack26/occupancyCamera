import unittest
from detection_prototype import DetectionPrototype

class TestDetectionPrototype(unittest.TestCase):
    def test_confidence_threshold(self):
        proto = DetectionPrototype(confidence_threshold=0.8)
        self.assertFalse(proto.process_detection('cam1', 0.7))
        self.assertTrue(proto.process_detection('cam1', 0.85))

    def test_per_camera_limits(self):
        proto = DetectionPrototype(per_camera_limits={'cam1': 2})
        self.assertTrue(proto.process_detection('cam1', 0.9))
        self.assertTrue(proto.process_detection('cam1', 0.9))
        self.assertFalse(proto.process_detection('cam1', 0.9))

    def test_hysteresis(self):
        proto = DetectionPrototype(confidence_threshold=0.8, hysteresis=0.1)
        self.assertTrue(proto.process_detection('cam1', 0.85))
        self.assertFalse(proto.process_detection('cam1', 0.82))  # below effective due to hysteresis
        proto.reset_camera('cam1')
        self.assertTrue(proto.process_detection('cam1', 0.82))

if __name__ == '__main__':
    unittest.main()