# SDR Hardware Options for Passive Radar

## Entry-Level (what the current project targets)

- **RTL-SDR Blog V4** (or V3) – Best value. Improved front-end filtering, better stability than generic RTL2832U sticks. Use two units.
- **Cost**: ~$40–50 each.
- **Limitation**: 8-bit, single tuner per stick, limited dynamic range.

## Better Dual-Channel Options

- **SDRplay RSPduo** – True dual-tuner, 14-bit, excellent for passive radar experiments. Higher cost but significantly better dynamic range and phase coherence options.
- **HackRF One + two units or clock sharing** – Wideband but still 8-bit; more flexible frequency coverage.
- **USRP B210 / B200mini** – Professional grade, dual-channel capable, higher dynamic range, more expensive and power-hungry.

## Future-Proof / Research Grade

- LimeSDR / LimeSDR Mini (with care around phase coherence)
- KrakenSDR (5-channel coherent) – Overkill for basic FM passive radar but excellent for direction finding and multi-static experiments.
- Any dual-channel SDR with external 10 MHz reference input for long-term stability.

## Practical Recommendations for Conservancies

1. Start with two RTL-SDR Blog V4 + Raspberry Pi 5 for proof-of-concept and simulation validation.
2. Move to RSPduo or similar once the geometry and software pipeline are proven in the field.
3. Always use good antennas (Yagi for reference, sector/discone for surveillance) and keep coaxial runs short.
4. Consider a GPS-disciplined oscillator (GPSDO) if multi-node synchronization becomes important.

## Power & Deployment Notes

A dual RTL-SDR + Pi 5 node draws roughly 8–12 W. A modest solar + battery system is realistic for many African conservancy sites.
