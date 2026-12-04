// CAM-482 Prototype: Camera Alert System with confidence threshold, per-camera limits, hysteresis
class CameraAlertSystem {
  constructor(config) {
    this.confidenceThreshold = config.confidenceThreshold || 0.8;
    this.perCameraLimits = config.perCameraLimits || {}; // e.g. { 'cam1': 5 }
    this.hysteresis = config.hysteresis || { cooldown: 300000, requiredConsecutive: 3 }; // 5 min cooldown, 3 consecutive
    this.cameraStates = {}; // track detections per camera
  }

  shouldAlert(cameraId, confidence, timestamp = Date.now()) {
    if (confidence < this.confidenceThreshold) return false;

    if (!this.cameraStates[cameraId]) {
      this.cameraStates[cameraId] = { count: 0, lastAlert: 0, consecutive: 0 };
    }
    const state = this.cameraStates[cameraId];

    // Per-camera limit check
    const limit = this.perCameraLimits[cameraId] || Infinity;
    if (state.count >= limit) return false;

    // Hysteresis: cooldown
    if (timestamp - state.lastAlert < this.hysteresis.cooldown) return false;

    // Hysteresis: consecutive detections
    state.consecutive++;
    if (state.consecutive < this.hysteresis.requiredConsecutive) return false;

    // Trigger alert
    state.count++;
    state.lastAlert = timestamp;
    state.consecutive = 0; // reset after alert
    return true;
  }
}

module.exports = CameraAlertSystem;