"use client";

import { NodeStatus } from "../../types/detection";

export default function NodePanel({ nodes }: { nodes: Record<string, NodeStatus> }) {
  const list = Object.values(nodes);
  return (
    <aside className="flex flex-col">
      <div className="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-[#8b9cb3] border-b border-[#1e2d42]">
        Sensor Nodes
      </div>
      <div className="flex-1 overflow-y-auto p-3 space-y-2">
        {list.length === 0 && (
          <div className="text-center text-[#8b9cb3] text-sm py-8">Waiting for nodes…</div>
        )}
        {list.map((n) => (
          <div key={n.node_id} className="bg-[#0d1520] border border-[#1e2d42] rounded-xl p-3">
            <div className="font-semibold text-sm">{n.name}</div>
            <div className="flex justify-between text-xs text-[#8b9cb3] mt-1">
              <span>{n.node_id}</span>
              <span className="text-[#00d4a8] font-mono">{n.event_count} events</span>
            </div>
          </div>
        ))}
      </div>
    </aside>
  );
}
