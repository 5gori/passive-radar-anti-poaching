# System Architecture

## Design Goals
- Maximize detection at the edge
- Remain functional with intermittent connectivity
- Be understandable by conservancy technical staff
- Support single and multi-node deployments

## Components

### Edge Sensor Node
- Dual RTL-SDR acquisition
- Cross-Ambiguity Function (CAF)
- Clutter suppression + CFAR detection
- Lightweight tracker
- MQTT / HTTPS event uplink

### Central Backend
- FastAPI + WebSockets
- Time-series storage (in-memory for demo, Timescale/Influx for production)
- Alert engine
- Live dashboard

### Data Model (simplified)
```json
{
  "event_id": "uuid",
  "node_id": "node-01",
  "timestamp": "ISO8601",
  "range_m": 1850,
  "doppler_hz": -23.4,
  "speed_mps_approx": 12.1,
  "confidence": 0.78,
  "track_id": "T-0482",
  "classification": "vehicle"
}
```
