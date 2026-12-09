#!/usr/bin/env python3
"""
Central backend for Passive Radar Anti-Poaching Net.
Provides REST API, WebSocket live stream, in-memory store, and high-performance dashboard.
"""

from __future__ import annotations

import asyncio
import uuid
from datetime import datetime, timezone
from typing import List, Dict, Optional
from collections import deque

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

class DetectionEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: f"evt-{uuid.uuid4().hex[:10]}")
    node_id: str
    timestamp: str
    range_m: float
    doppler_hz: float
    speed_mps_approx: float
    confidence: float
    track_id: str
    classification: str = "unknown"
    source: str = "edge"

class NodeStatus(BaseModel):
    node_id: str
    name: str
    last_seen: str
    status: str = "online"
    event_count: int = 0
    lat: float = 0.0
    lon: float = 0.0

MAX_EVENTS = 2000
events: deque = deque(maxlen=MAX_EVENTS)
nodes: Dict[str, NodeStatus] = {}
connected_clients: List[WebSocket] = []

app = FastAPI(title="Passive Radar Anti-Poaching Net", version="0.9.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

async def broadcast(event: dict):
    dead = []
    for ws in connected_clients:
        try:
            await ws.send_json(event)
        except Exception:
            dead.append(ws)
    for ws in dead:
        if ws in connected_clients:
            connected_clients.remove(ws)

def update_node(event: DetectionEvent):
    now = datetime.now(timezone.utc).isoformat()
    if event.node_id not in nodes:
        nodes[event.node_id] = NodeStatus(
            node_id=event.node_id, name=event.node_id, last_seen=now, event_count=1
        )
    else:
        nodes[event.node_id].last_seen = now
        nodes[event.node_id].event_count += 1
        nodes[event.node_id].status = "online"

@app.post("/api/v1/events")
async def ingest_event(event: DetectionEvent):
    events.appendleft(event.model_dump())
    update_node(event)
    await broadcast({"type": "detection", "data": event.model_dump()})
    return {"status": "ok", "event_id": event.event_id}

@app.get("/api/v1/events")
async def list_events(limit: int = 100, node_id: Optional[str] = None):
    result = list(events)
    if node_id:
        result = [e for e in result if e["node_id"] == node_id]
    return result[:limit]

@app.get("/api/v1/nodes")
async def list_nodes():
    return list(nodes.values())

@app.get("/api/v1/stats")
async def stats():
    return {
        "total_events": len(events),
        "active_nodes": len([n for n in nodes.values() if n.status == "online"]),
        "connected_dashboards": len(connected_clients),
        "server_time": datetime.now(timezone.utc).isoformat(),
    }

@app.websocket("/ws/live")
async def websocket_live(websocket: WebSocket):
    await websocket.accept()
    connected_clients.append(websocket)
    for ev in list(events)[:30]:
        await websocket.send_json({"type": "detection", "data": ev})
    try:
        while True:
            data = await websocket.receive_text()
            if data == "ping":
                await websocket.send_json({"type": "pong"})
    except WebSocketDisconnect:
        if websocket in connected_clients:
            connected_clients.remove(websocket)

@app.get("/", response_class=HTMLResponse)
async def dashboard():
    return FileResponse("static/index.html")

app.mount("/static", StaticFiles(directory="static"), name="static")

async def demo_injector():
    import random
    await asyncio.sleep(2)
    demo_nodes = [
        {"id": "node-north", "name": "North Ridge", "lat": -0.31, "lon": 36.08},
        {"id": "node-river", "name": "River Corridor", "lat": -0.28, "lon": 36.12},
        {"id": "node-gate", "name": "Main Gate Sector", "lat": -0.33, "lon": 36.05},
    ]
    for n in demo_nodes:
        nodes[n["id"]] = NodeStatus(
            node_id=n["id"], name=n["name"],
            last_seen=datetime.now(timezone.utc).isoformat(),
            lat=n["lat"], lon=n["lon"]
        )
    while True:
        node = random.choice(demo_nodes)
        speed = random.uniform(2.5, 28)
        event = DetectionEvent(
            node_id=node["id"],
            timestamp=datetime.now(timezone.utc).isoformat(),
            range_m=round(random.uniform(800, 11000), 1),
            doppler_hz=round(random.uniform(-40, 40), 2),
            speed_mps_approx=round(speed, 2),
            confidence=round(random.uniform(0.55, 0.96), 3),
            track_id=f"T-{uuid.uuid4().hex[:6]}",
            classification="vehicle" if speed > 7 else "possible_person_or_animal",
            source="demo",
        )
        events.appendleft(event.model_dump())
        update_node(event)
        await broadcast({"type": "detection", "data": event.model_dump()})
        await asyncio.sleep(random.uniform(1.8, 4.5))

@app.on_event("startup")
async def startup():
    asyncio.create_task(demo_injector())

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
