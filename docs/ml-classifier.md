# ML Classifier Design for Target Discrimination

## Goal

Reduce false alarms and give rangers more actionable labels:

- vehicle
- larger drone
- possible person / animal group
- clutter / multipath artefact

## Feature Set (from CAF / track)

For each track or strong detection we extract:

- Peak power / SNR
- Range extent (spread across range bins)
- Doppler extent / micro-Doppler signature if integration time allows
- Track speed statistics (mean, variance, acceleration)
- Persistence (how many consecutive CAFs the track survived)
- Polarization features (if dual-pol hardware is later added)
- Contextual features (time of day, known road proximity, etc.)

## Model Choices (lightweight for edge or central)

1. **Classical baseline (recommended first)**  
   scikit-learn Random Forest or Gradient Boosting on the hand-crafted features above.  
   Tiny, fast, easy to explain to rangers.

2. **Tiny neural net**  
   A small MLP or 1-D CNN on a short CAF patch around the detection.  
   Export to ONNX / TensorFlow Lite for Raspberry Pi or even microcontroller.

3. **Future**  
   Self-supervised pre-training on large amounts of unlabeled CAF data, then fine-tune with a small labeled set from controlled tests.

## Training Data Strategy

- Controlled experiments with known vehicles, drones, and walking groups (see `docs/controlled-testing.md`)
- Hard negative mining from real conservancy false alarms
- Synthetic augmentation by adding realistic multipath and noise to clean recordings

## Integration Point

The classifier sits after the tracker:

```
CAF → CFAR → Tracker → Feature extraction → Classifier → Alert engine
```

Only tracks that pass both kinematic filters **and** the classifier confidence threshold generate high-priority alerts.

## Current Status

The architecture is defined. The next concrete step is to instrument the edge/central pipeline to log the feature vector for every track so that a labeled dataset can be built during field trials.
