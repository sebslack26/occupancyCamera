// Tests for CAM-482 Prototype
const CameraAlertSystem = require('./prototype');

describe('CameraAlertSystem', () => {
  let system;

  beforeEach(() => {
    system = new CameraAlertSystem({
      confidenceThreshold: 0.8,
      perCameraLimits: { 'cam1': 2 },
      hysteresis: { cooldown: 1000, requiredConsecutive: 2 }
    });
  });

  test('alerts when above threshold and hysteresis met', () => {
    const ts = Date.now();
    expect(system.shouldAlert('cam1', 0.9, ts)).toBe(false); // first consecutive
    expect(system.shouldAlert('cam1', 0.9, ts + 100)).toBe(true); // second -> alert
  });

  test('respects confidence threshold', () => {
    expect(system.shouldAlert('cam1', 0.7)).toBe(false);
  });

  test('respects per-camera limits', () => {
    const ts = Date.now();
    system.shouldAlert('cam1', 0.9, ts);
    system.shouldAlert('cam1', 0.9, ts + 100);
    expect(system.shouldAlert('cam1', 0.9, ts + 200)).toBe(false); // limit 2 reached
  });

  test('respects cooldown hysteresis', () => {
    const ts = Date.now();
    system.shouldAlert('cam1', 0.9, ts);
    system.shouldAlert('cam1', 0.9, ts + 100);
    expect(system.shouldAlert('cam1', 0.9, ts + 200)).toBe(false); // within cooldown
  });
});