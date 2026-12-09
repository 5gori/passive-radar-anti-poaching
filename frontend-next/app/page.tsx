"use client";

import { useEffect, useState, useRef } from "react";
import { DetectionEvent, NodeStatus } from "../../types/detection";
import EventFeed from "../components/EventFeed";
import NodePanel from "../components/NodePanel";
import StatsBar from "../components/StatsBar";
import { RadarWebSocket, getRadarWsUrl } from "../lib/websocket";

export default function DashboardPage() {
  const [events, setEvents] = useState<DetectionEvent[]>([]);
  const [nodes, setNodes] = useState<Record<string, NodeStatus>>({});
  const [connected, setConnected] = useState(false);
  const wsRef = useRef<RadarWebSocket | null>(null);

  useEffect(() => {
    const handleEvent = (ev: DetectionEvent) => {
      setEvents((prev) => [ev, ...prev].slice(0, 60));
      setNodes((prev) => ({
        ...prev,
        [ev.node_id]: {
          node_id: ev.node_id,
          name: prev[ev.node_id]?.name || ev.node_id,
          last_seen: ev.timestamp,
          status: "online",
          event_count: (prev[ev.node_id]?.event_count || 0) + 1,
        },
      }));
      setConnected(true);
    };

    // Connect to real FastAPI WebSocket
    // When running Next.js on :3000 and FastAPI on :8000 you may need to set NEXT_PUBLIC_BACKEND=localhost:8000
    const backend = process.env.NEXT_PUBLIC_BACKEND || undefined;
    const url = getRadarWsUrl(backend);
    const client = new RadarWebSocket(url, handleEvent);
    client.connect();
    wsRef.current = client;

    return () => {
      client.disconnect();
    };
  }, []);

  return (
    <div className="min-h-screen bg-[#070b10] text-[#e6edf7] font-sans">
      <header className="flex items-center justify-between px-6 h-16 border-b border-[#1e2d42] bg-[#0d1520]/backdrop-blur">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded-lg bg-gradient-to-br from-[#00d4a8] to-[#00b4d8] flex items-center justify-center font-bold text-[#001a14] text-sm">
            PR
          </div>
          <div>
            <h1 className="text-[17px] font-semibold tracking-tight">Passive Radar Anti-Poaching Net</h1>
            <p className="text-[11px] text-[#8b9cb3]">Live WebSocket · Next.js</p>
          </div>
        </div>
        <StatsBar connected={connected} eventCount={events.length} nodeCount={Object.keys(nodes).length} />
      </header>

      <main className="grid grid-cols-[320px_1fr_340px] h-[calc(100vh-64px)]">
        <NodePanel nodes={nodes} />
        <EventFeed events={events} />
        <aside className="border-l border-[#1e2d42] p-4 overflow-y-auto">
          <h2 className="text-xs font-semibold uppercase tracking-wider text-[#8b9cb3] mb-3">Connection</h2>
          <p className="text-sm text-[#8b9cb3] leading-relaxed">
            Connected to FastAPI <code className="text-[#00d4a8]">/ws/live</code>.
            Set <code className="text-[#00d4a8]">NEXT_PUBLIC_BACKEND</code> if the API runs on a different host.
          </p>
        </aside>
      </main>
    </div>
  );
}
