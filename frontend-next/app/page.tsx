"use client";

import { useEffect, useState } from "react";
import { DetectionEvent, NodeStatus } from "../../types/detection";
import EventFeed from "../components/EventFeed";
import NodePanel from "../components/NodePanel";
import StatsBar from "../components/StatsBar";

export default function DashboardPage() {
  const [events, setEvents] = useState<DetectionEvent[]>([]);
  const [nodes, setNodes] = useState<Record<string, NodeStatus>>({});
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    // In production this connects to the FastAPI WebSocket
    // For demo we simulate
    const interval = setInterval(() => {
      const demo: DetectionEvent = {
        event_id: `evt-${Math.random().toString(36).slice(2, 8)}`,
        node_id: ["node-north", "node-river", "node-gate"][Math.floor(Math.random() * 3)],
        timestamp: new Date().toISOString(),
        range_m: Math.round(800 + Math.random() * 10000),
        doppler_hz: Math.round((Math.random() - 0.5) * 80),
        speed_mps_approx: +(2 + Math.random() * 25).toFixed(1),
        confidence: +(0.55 + Math.random() * 0.4).toFixed(3),
        track_id: `T-${Math.random().toString(36).slice(2, 8)}`,
        classification: Math.random() > 0.6 ? "vehicle" : "possible_person_or_animal",
        source: "demo",
      };
      setEvents((prev) => [demo, ...prev].slice(0, 50));
      setNodes((prev) => ({
        ...prev,
        [demo.node_id]: {
          node_id: demo.node_id,
          name: demo.node_id,
          last_seen: demo.timestamp,
          status: "online",
          event_count: (prev[demo.node_id]?.event_count || 0) + 1,
        },
      }));
      setConnected(true);
    }, 2500);
    return () => clearInterval(interval);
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
            <p className="text-[11px] text-[#8b9cb3]">Conservation Command Interface (Next.js)</p>
          </div>
        </div>
        <StatsBar connected={connected} eventCount={events.length} nodeCount={Object.keys(nodes).length} />
      </header>

      <main className="grid grid-cols-[320px_1fr_340px] h-[calc(100vh-64px)]">
        <NodePanel nodes={nodes} />
        <EventFeed events={events} />
        <aside className="border-l border-[#1e2d42] p-4">
          <h2 className="text-xs font-semibold uppercase tracking-wider text-[#8b9cb3] mb-3">System</h2>
          <p className="text-sm text-[#8b9cb3]">Next.js + TypeScript version of the live dashboard. Connects to the same FastAPI backend via WebSocket in production.</p>
        </aside>
      </main>
    </div>
  );
}
