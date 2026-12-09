/**
 * Shared TypeScript types for Passive Radar Anti-Poaching Net
 * Used by Next.js frontend and any TypeScript clients.
 */

export interface DetectionEvent {
  event_id: string;
  node_id: string;
  timestamp: string;
  range_m: number;
  doppler_hz: number;
  speed_mps_approx: number;
  confidence: number;
  track_id: string;
  classification: "vehicle" | "possible_person_or_animal" | "unknown" | string;
  source?: "edge" | "demo" | "simulation";
}

export interface NodeStatus {
  node_id: string;
  name: string;
  last_seen: string;
  status: "online" | "offline" | "degraded";
  event_count: number;
  lat?: number;
  lon?: number;
}

export interface SystemStats {
  total_events: number;
  active_nodes: number;
  connected_dashboards: number;
  server_time: string;
}
