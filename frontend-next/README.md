# Next.js Dashboard (Vercel-ready)

This folder is prepared for a clean Next.js + TypeScript version of the monitoring dashboard, optimized for Vercel deployment.

## Planned structure

- `app/` — App Router pages
- `components/` — Live feed, node cards, range-Doppler viz
- `lib/types.ts` — Shared types (also available in `/types/detection.ts`)
- `lib/api.ts` — Fetch + WebSocket helpers

## Deploy to Vercel

1. Import the GitHub repo on Vercel
2. Set Root Directory to `frontend-next` (after scaffolding)
3. Deploy

For now the full working dashboard lives in `backend/static/index.html` and can be served by the FastAPI backend.
