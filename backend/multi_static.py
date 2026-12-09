"""
Multi-static association layer.

Takes tracks / detections from multiple nodes and associates them
into higher-level multi-static tracks using time window + range/Doppler consistency.
This is the Phase-1 implementation described in docs/multi-static-geometry.md.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone, timedelta
from typing import List, Dict, Optional
import uuid


@dataclass
class NodeDetection:
    node_id: str
    timestamp: datetime
    range_m: float
    doppler_hz: float
    speed_mps: float
    confidence: float
    track_id: str
    classification: str = "unknown"


@dataclass
class MultiStaticTrack:
    mtrack_id: str
    detections: List[NodeDetection] = field(default_factory=list)
    first_seen: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_seen: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    node_ids: set = field(default_factory=set)
    avg_confidence: float = 0.0
    classification: str = "unknown"

    def update_stats(self):
        if not self.detections:
            return
        self.last_seen = max(d.timestamp for d in self.detections)
        self.node_ids = {d.node_id for d in self.detections}
        self.avg_confidence = sum(d.confidence for d in self.detections) / len(self.detections)
        # Prefer vehicle if any detection says so
        classes = [d.classification for d in self.detections]
        self.classification = "vehicle" if "vehicle" in classes else classes[-1]


class MultiStaticAssociator:
    """
    Simple time-window + kinematic consistency associator.
    Later phases will add multilateration using node geometry.
    """

    def __init__(
        self,
        time_window_s: float = 4.0,
        max_range_diff_m: float = 800.0,
        max_doppler_diff_hz: float = 25.0,
    ):
        self.time_window = timedelta(seconds=time_window_s)
        self.max_range_diff_m = max_range_diff_m
        self.max_doppler_diff_hz = max_doppler_diff_hz
        self.tracks: List[MultiStaticTrack] = []

    def _compatible(self, a: NodeDetection, b: NodeDetection) -> bool:
        if a.node_id == b.node_id:
            return False  # same node already handled by single-node tracker
        dt = abs((a.timestamp - b.timestamp).total_seconds())
        if dt > self.time_window.total_seconds():
            return False
        if abs(a.range_m - b.range_m) > self.max_range_diff_m:
            return False
        if abs(a.doppler_hz - b.doppler_hz) > self.max_doppler_diff_hz:
            return False
        return True

    def add_detection(self, det: NodeDetection) -> Optional[MultiStaticTrack]:
        # Try to associate with an existing multi-static track
        for mtrack in self.tracks:
            if any(self._compatible(det, existing) for existing in mtrack.detections):
                mtrack.detections.append(det)
                mtrack.update_stats()
                return mtrack

        # Create new multi-static track
        mtrack = MultiStaticTrack(
            mtrack_id=f"MS-{uuid.uuid4().hex[:8]}",
            detections=[det],
        )
        mtrack.update_stats()
        self.tracks.append(mtrack)
        return mtrack

    def prune(self, max_age_s: float = 30.0):
        cutoff = datetime.now(timezone.utc) - timedelta(seconds=max_age_s)
        self.tracks = [t for t in self.tracks if t.last_seen > cutoff]

    def active_tracks(self) -> List[MultiStaticTrack]:
        return [t for t in self.tracks if len(t.node_ids) >= 1]
