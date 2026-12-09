# Multi-Static Geometry Design

## Concept

In classic bistatic passive radar one receiver uses one illuminator.  
**Multi-static** passive radar uses multiple surveillance receivers (and optionally multiple illuminators) that share timing and geometry information. This yields:

- Better localization (intersection of multiple bistatic ellipses/hyperbolas)
- Improved detection probability through spatial diversity
- Ability to resolve velocity vectors more accurately
- Higher resistance to terrain masking

## Architecture for This Project

```
                    FM Illuminator(s)
                           │
           ┌───────────────┼───────────────┐
           │               │               │
      Reference        Surveillance    Surveillance
      (shared)         Node A           Node B ...
           │               │               │
           └───────────────┴───────────────┘
                           │
                    Central Fusion
```

### Key Requirements

1. **Time synchronization** – GPS-disciplined oscillators or Precision Time Protocol (PTP) so that range bins from different nodes can be aligned.
2. **Shared reference** – Either a single high-quality reference receiver whose IQ is distributed, or each node captures its own reference and the central system compensates.
3. **Geometry database** – Precise lat/lon/altitude of every node and of the FM transmitters used.
4. **Fusion algorithms** –
   - Simple: associate tracks by time + rough range consistency
   - Advanced: multilateration / ellipse intersection + Kalman filter in Cartesian coordinates

### Implementation Roadmap

- Phase 1: Two nodes + central association by time window and Doppler consistency
- Phase 2: Add GPS timing + basic multilateration
- Phase 3: Full multi-static tracker with uncertainty ellipses on the map

The current single-node tracker is designed so that track messages already contain enough information (range, Doppler, timestamp, node_id) to feed a multi-static fusion layer without changing the edge software.
