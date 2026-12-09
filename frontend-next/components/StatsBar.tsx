"use client";

export default function StatsBar({
  connected,
  eventCount,
  nodeCount,
}: {
  connected: boolean;
  eventCount: number;
  nodeCount: number;
}) {
  return (
    <div className="flex items-center gap-4 text-sm">
      <div className="flex items-center gap-2 px-3 py-1.5 bg-[#121c2a] border border-[#1e2d42] rounded-full">
        <div className={`w-2 h-2 rounded-full ${connected ? "bg-[#00d4a8] shadow-[0_0_8px_#00d4a8]" : "bg-yellow-500"}`} />
        <span>{connected ? "Live" : "Connecting…"}</span>
      </div>
      <div className="px-3 py-1.5 bg-[#121c2a] border border-[#1e2d42] rounded-full">
        Nodes <strong>{nodeCount}</strong>
      </div>
      <div className="px-3 py-1.5 bg-[#121c2a] border border-[#1e2d42] rounded-full">
        Events <strong>{eventCount}</strong>
      </div>
    </div>
  );
}
