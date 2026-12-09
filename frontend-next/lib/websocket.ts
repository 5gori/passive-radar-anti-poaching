/**
 * WebSocket client for the Passive Radar FastAPI backend.
 * Connects to /ws/live and streams DetectionEvent objects.
 */

import { DetectionEvent } from "../../types/detection";

export type MessageHandler = (event: DetectionEvent) => void;

export class RadarWebSocket {
  private ws: WebSocket | null = null;
  private url: string;
  private onMessage: MessageHandler;
  private reconnectDelay = 2000;
  private shouldReconnect = true;

  constructor(url: string, onMessage: MessageHandler) {
    this.url = url;
    this.onMessage = onMessage;
  }

  connect() {
    if (this.ws?.readyState === WebSocket.OPEN) return;

    this.ws = new WebSocket(this.url);

    this.ws.onopen = () => {
      console.log("[RadarWS] Connected");
      // Keep-alive
      this.ping();
    };

    this.ws.onmessage = (msg) => {
      try {
        const payload = JSON.parse(msg.data);
        if (payload.type === "detection" && payload.data) {
          this.onMessage(payload.data as DetectionEvent);
        }
      } catch (e) {
        console.warn("[RadarWS] Bad message", e);
      }
    };

    this.ws.onclose = () => {
      console.log("[RadarWS] Disconnected");
      if (this.shouldReconnect) {
        setTimeout(() => this.connect(), this.reconnectDelay);
      }
    };

    this.ws.onerror = (err) => {
      console.error("[RadarWS] Error", err);
    };
  }

  private ping() {
    if (this.ws?.readyState === WebSocket.OPEN) {
      this.ws.send("ping");
      setTimeout(() => this.ping(), 15000);
    }
  }

  disconnect() {
    this.shouldReconnect = false;
    this.ws?.close();
  }
}

/** Helper to build the correct ws/wss URL from the current page */
export function getRadarWsUrl(backendHost?: string): string {
  if (backendHost) {
    const proto = backendHost.startsWith("https") ? "wss" : "ws";
    return `${proto}://${backendHost.replace(/^https?:\/\//, "")}/ws/live`;
  }
  // Same origin or localhost fallback
  const proto = typeof window !== "undefined" && window.location.protocol === "https:" ? "wss" : "ws";
  const host = typeof window !== "undefined" ? window.location.host : "localhost:8000";
  return `${proto}://${host}/ws/live`;
}
