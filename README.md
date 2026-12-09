# Passive Radar Anti-Poaching Net

**Low-cost, non-emitting intrusion detection for wildlife conservancies using existing FM broadcast signals.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Conservation](https://img.shields.io/badge/purpose-wildlife%20protection-green.svg)]()

> Designed exclusively for legitimate conservation and anti-poaching use inside protected areas by authorized organizations. **Not** a general-purpose surveillance tool.

## Why This Exists

Traditional radar emits energy that poachers can sometimes detect. Passive radar listens to existing commercial FM broadcasts and detects reflections from moving objects (vehicles, larger drones, groups of people) without transmitting anything itself.

## Realistic Scope

**Can do (good geometry + clear terrain):** early warning of vehicles and larger drones, 24/7 low-power operation.

**Cannot reliably do with consumer RTL-SDR:** single slow-walking humans under dense canopy, or match military passive radar performance.

This is a **complement** to camera traps, acoustic sensors and patrols.

## Live Repository

https://github.com/5gori/passive-radar-anti-poaching

## Quick Start (No Hardware Needed)

```bash
git clone https://github.com/5gori/passive-radar-anti-poaching.git
cd passive-radar-anti-poaching/backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

Open **http://localhost:8000** — the high-performance dark command dashboard will start showing live simulated detections immediately.

## Core Components

- **Edge** (`edge/`) — Dual-channel CAF, CFAR detection, simple tracker + high-quality simulation mode
- **Backend** (`backend/`) — FastAPI + WebSocket live feed + beautiful real-time UI
- **Docs** — Architecture, hardware BOM, controlled testing protocol, strict ethics policy

## Ethics

Use only where you have legal authority, with proper approvals, solely for protecting wildlife and rangers. See `docs/ethics-and-legal.md`.

## License

MIT
