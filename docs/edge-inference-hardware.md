# Edge Inference Hardware for the Classifier & Future ML Models

Once the scikit-learn (or ONNX) classifier is trained, we want to run it on the sensor node or on a small central box without shipping raw IQ.

## Current Target Platforms

### Raspberry Pi 5 (baseline)
- Plenty of CPU for the existing CAF + CFAR + tracker.
- Can run a small scikit-learn model or a quantized ONNX model via ONNX Runtime.
- With the official AI Kit / Hailo-8L module it gains serious neural-network acceleration.

### Google Coral (USB or M.2 / PCIe)
- Excellent for TensorFlow Lite / Edge TPU models.
- Very low power.
- Good choice if we move to a small CNN on CAF patches.

### NVIDIA Jetson family
- Jetson Nano / Orin Nano – CUDA + TensorRT.
- Overkill for a random-forest classifier but ideal if we later add more advanced micro-Doppler or multi-static neural fusion.
- Higher power draw (important for solar nodes).

### Other options
- Intel Neural Compute Stick / OpenVINO on x86 or some SBCs.
- Hailo, Axelera, or other M.2 accelerators on Pi / Rockchip boards.
- Pure CPU (Pi 5, Orange Pi 5, etc.) is sufficient for the first classical ML models.

## Power & Deployment Considerations

- Solar-powered nodes prefer the lowest TDP solution that still meets latency targets (Coral or Hailo on Pi 5 are attractive).
- Central fusion box can be a small Jetson or a mini-PC; power is less constrained.

## Software Path

1. Train RandomForest / GradientBoosting offline → export with joblib or convert to ONNX.
2. Run on Pi 5 with plain scikit-learn or ONNX Runtime (no accelerator needed).
3. If we move to neural models, quantize and deploy to Coral / Hailo / TensorRT.

The classifier stub already logs features to CSV so a training set can be built during field trials before any accelerator is purchased.
