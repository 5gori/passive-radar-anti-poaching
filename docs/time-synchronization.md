# Time Synchronization Protocols for Multi-Static Passive Radar

Accurate time alignment between nodes is essential for multi-static association and later multilateration.

## Requirements

- Sub-millisecond to tens-of-microseconds accuracy is desirable for FM-based passive radar at typical ranges.
- Absolute UTC alignment is useful for correlating with other sensors (camera traps, patrol logs).

## Practical Options (ranked for field conservancy use)

### 1. GPS Disciplined Oscillator (GPSDO) — Recommended starting point
- A small GPS receiver + disciplined 10 MHz / 1 PPS output.
- Provides absolute UTC and excellent long-term stability.
- Many SDRs (USRP, some LimeSDR, SDRplay with accessories) accept an external 10 MHz reference.
- Raspberry Pi can timestamp events against the 1 PPS.
- Cost: $50–200 for decent modules.

### 2. Precision Time Protocol (PTP / IEEE 1588)
- Network-based, sub-microsecond possible on good LANs.
- Requires PTP-aware switches for best results (boundary/ordinary clocks).
- Excellent when nodes are connected by Ethernet or fiber.
- Over Wi-Fi or long radio links performance degrades.

### 3. Network Time Protocol (NTP)
- Easy and everywhere, but typical accuracy is 1–10 ms on the public internet and better on a local GPS-backed NTP server.
- Sufficient for coarse association (Phase-1 multi-static) but marginal for precise multilateration.

### 4. White Rabbit (CERN)
- Sub-nanosecond, fiber-based.
- Overkill and expensive for most anti-poaching deployments, but the gold standard for research multi-static systems.

### 5. Software-only alignment
- Cross-correlate the reference channels of different nodes against a common strong FM signal to estimate relative delay and clock drift.
- Useful as a fallback or for calibration, but not a substitute for a stable hardware reference over long periods.

## Recommended Architecture for This Project

1. Equip every edge node with a low-cost GPSDO (or at least a GPS module providing 1 PPS).
2. Timestamp every CAF / detection with the GPS-derived UTC.
3. Run a local NTP/PTP server at the central site for nodes that have network connectivity.
4. Use the multi-static associator’s time window (currently a few seconds) which is tolerant of modest residual errors while the GPSDO solution is rolled out.

## Implementation Notes

- The `DetectionEvent` already carries an ISO timestamp; ensure the edge software sets it from a GPS-synced clock.
- Future: add a `time_quality` field (GPS lock, estimated error in microseconds) so the fusion layer can weight measurements.
