"""
Cross-Ambiguity Function (CAF) processor for passive radar.
"""

from __future__ import annotations

import numpy as np
from scipy import signal
from typing import Tuple


def compute_caf(
    ref: np.ndarray,
    surv: np.ndarray,
    sample_rate: float,
    max_range_m: float = 15000.0,
    max_doppler_hz: float = 150.0,
    c: float = 3e8,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    n = min(len(ref), len(surv))
    ref = ref[:n].astype(np.complex64)
    surv = surv[:n].astype(np.complex64)

    ref = ref / (np.linalg.norm(ref) + 1e-12)
    surv = surv / (np.linalg.norm(surv) + 1e-12)

    max_delay_s = max_range_m / c
    max_lag = int(max_delay_s * sample_rate)
    max_lag = min(max_lag, n // 4)

    n_doppler = 64
    doppler_axis = np.linspace(-max_doppler_hz, max_doppler_hz, n_doppler)

    caf = np.zeros((n_doppler, max_lag), dtype=np.float32)
    t = np.arange(n) / sample_rate

    for i, fd in enumerate(doppler_axis):
        shifted = surv * np.exp(-1j * 2 * np.pi * fd * t)
        corr = signal.correlate(shifted, ref, mode="full", method="fft")
        mid = len(corr) // 2
        caf[i, :] = np.abs(corr[mid : mid + max_lag])

    range_axis = np.arange(max_lag) * (c / sample_rate)
    return caf, range_axis, doppler_axis


def simple_clutter_cancel(caf: np.ndarray, zero_doppler_width: int = 3) -> np.ndarray:
    cleaned = caf.copy()
    center = caf.shape[0] // 2
    lo = max(0, center - zero_doppler_width)
    hi = min(caf.shape[0], center + zero_doppler_width + 1)
    cleaned[lo:hi, :] *= 0.15
    return cleaned
