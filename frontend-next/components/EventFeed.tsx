"use client";

import { DetectionEvent } from "../../types/detection";

export default function EventFeed({ events }: { events: DetectionEvent[] }) {
  return (
    <section className="border-x border-[#1e2d42] flex flex-col">
      <div className="px-4 py-3 text-xs font-semibold uppercase tracking-wider text-[#8b9cb3] border-b border-[#1e2d42]">
        Live Detections
      </div>
      <div className="flex-1 overflow-y-auto p-3 space-y-2">
        {events.length === 0 && (
          <div className="text-center text-[#8b9cb3] text-sm py-10">Listening for movement…</div>
        )}
        {events.map((ev) => (
          <div
            key={ev.event_id}
            className="grid grid-cols-[70px_1fr_auto] gap-3 items-center p-3 bg-[#0d1520] border border-[#1e2d42] rounded-lg"
          >
            <div className="font-mono text-[#00d4a8] font-medium">{Math.round(ev.range_m)} m</div>
            <div>
              <div className="text-sm font-medium">{ev.track_id} · {ev.node_id}</div>
              <div className="text-xs text-[#8b9cb3]">
                {ev.speed_mps_approx} m/s · conf {(ev.confidence * 100).toFixed(0)}%
              </div>
            </div>
            <span
              className={`text-[11px] font-semibold px-2 py-0.5 rounded ${
                ev.classification.includes("vehicle")
                  ? "bg-blue-500/15 text-blue-400"
                  : "bg-purple-500/15 text-purple-400"
              }`}
            >
              {ev.classification.replace(/_/g, " ")}
            </span>
          </div>
        ))}
      </div>
    </section>
  );
}
