"""
Scikit-learn classifier stub for target discrimination.

Extracts features from tracks/detections and logs them for later supervised training.
A real model can be trained offline and loaded here via joblib / ONNX.
"""

from __future__ import annotations

import json
import csv
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict

# Optional: uncomment when scikit-learn is installed in the environment
# from sklearn.ensemble import RandomForestClassifier
# import joblib

FEATURE_LOG = Path("feature_log.csv")


@dataclass
class TrackFeatures:
    track_id: str
    timestamp: str
    range_m: float
    doppler_hz: float
    speed_mps: float
    confidence: float
    track_length: int          # number of detections in the track
    speed_variance: float      # placeholder – compute from history
    range_extent: float        # how spread the detections are in range
    node_id: str
    classification_label: str  # ground-truth or current heuristic label


def extract_features(
    track_id: str,
    detections: List[Dict[str, Any]],
    node_id: str,
    label: str = "unknown",
) -> TrackFeatures:
    """Turn a list of detections belonging to one track into a feature vector."""
    ranges = [d["range_m"] for d in detections]
    speeds = [d.get("speed_mps_approx", abs(d.get("doppler_hz", 0)) * 1.5) for d in detections]
    confs = [d.get("confidence", 0.5) for d in detections]

    return TrackFeatures(
        track_id=track_id,
        timestamp=datetime.now(timezone.utc).isoformat(),
        range_m=sum(ranges) / len(ranges),
        doppler_hz=detections[-1].get("doppler_hz", 0.0),
        speed_mps=sum(speeds) / len(speeds),
        confidence=sum(confs) / len(confs),
        track_length=len(detections),
        speed_variance=_variance(speeds),
        range_extent=max(ranges) - min(ranges) if ranges else 0.0,
        node_id=node_id,
        classification_label=label,
    )


def _variance(values: List[float]) -> float:
    if len(values) < 2:
        return 0.0
    mean = sum(values) / len(values)
    return sum((v - mean) ** 2 for v in values) / len(values)


def log_features(feat: TrackFeatures, path: Path = FEATURE_LOG):
    """Append a feature row to CSV for later training."""
    write_header = not path.exists()
    with path.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=asdict(feat).keys())
        if write_header:
            writer.writeheader()
        writer.writerow(asdict(feat))


class TargetClassifier:
    """
    Stub classifier.
    - In the beginning it only logs features.
    - Later: load a trained RandomForest / ONNX model and predict.
    """

    def __init__(self, model_path: Optional[str] = None):
        self.model = None
        # if model_path and Path(model_path).exists():
        #     self.model = joblib.load(model_path)

    def predict(self, feat: TrackFeatures) -> str:
        # Log every sample for the training set
        log_features(feat)

        if self.model is None:
            # Heuristic fallback until a real model is trained
            if feat.speed_mps > 7.0 and feat.track_length >= 3:
                return "vehicle"
            if feat.speed_mps < 3.0 and feat.range_extent < 150:
                return "possible_person_or_animal"
            return "unknown"

        # Real model path (uncomment when ready)
        # X = [[feat.range_m, feat.speed_mps, feat.confidence, feat.track_length, feat.speed_variance, feat.range_extent]]
        # return self.model.predict(X)[0]

        return feat.classification_label
