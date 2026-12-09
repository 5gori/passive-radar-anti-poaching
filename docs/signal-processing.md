# Passive Radar Signal Processing Deep Dive

## Core Concept: Passive Coherent Location (PCL)

Passive radar exploits existing transmitters (FM, DVB-T, cellular, etc.) as illuminators of opportunity. The receiver has two channels:

1. **Reference channel** – points toward the transmitter and captures a clean copy of the transmitted waveform.
2. **Surveillance channel** – points toward the area of interest and captures the weak reflections from targets plus direct-path leakage and clutter.

The key operation is the **Cross-Ambiguity Function (CAF)**:

```
CAF(τ, f_d) = ∫ s_surv(t) · s_ref*(t − τ) · exp(−j2π f_d t) dt
```

Where:
- τ = time delay → range (R = c·τ)
- f_d = Doppler frequency → radial velocity

## Practical Pipeline for FM + RTL-SDR

1. **Acquisition** – Dual RTL-SDR tuned to the same strong FM carrier (typically 88–108 MHz). Sample rates of 1.2–2.4 MHz are common to keep CPU load manageable on a Raspberry Pi.
2. **Pre-processing** – DC removal, optional digital filtering, coarse time alignment between the two channels.
3. **CAF computation** – Usually done via FFT-based cross-correlation for each Doppler bin (or a 2-D FFT approach for efficiency).
4. **Clutter cancellation** – Critical. Simple zero-Doppler notching is a starting point; better methods use adaptive filters or extensive cancellation techniques that project out the direct path and stationary clutter subspace.
5. **Detection** – Cell-Averaging CFAR or Ordered-Statistic CFAR on the range-Doppler surface.
6. **Tracking** – Nearest-neighbor or basic Kalman filter across successive CAFs to form tracks and reject transient false alarms.

## Key Challenges with Consumer Hardware

- Limited dynamic range (8-bit ADC on classic RTL-SDR) → strong direct-path can mask weak targets.
- Frequency stability and sample-clock drift between two separate sticks → requires software alignment or better hardware (dual-tuner SDRs, GPSDO).
- Geometry dependence – detection range and accuracy are highly sensitive to the transmitter–receiver–target triangle.
- Multipath and foliage attenuation severely degrade performance in dense bush.

## Performance Expectations (realistic)

With good geometry, a strong FM illuminator, and clear terrain, detection of vehicles and larger drones at several kilometres is achievable. Single walking humans under dense canopy remain very difficult with RTL-SDR class hardware.

## Recommended Further Reading

- Classic PCL literature (Howland, Griffiths, etc.)
- Open-source efforts around GNU Radio passive radar flowgraphs
- Research papers on FM-based passive radar for low-cost sensing
