#!/usr/bin/env bash
# Quick local launcher for Passive Radar Anti-Poaching Net
set -euo pipefail

echo "Starting Passive Radar Anti-Poaching Net (simulation mode)..."

cd "$(dirname "$0")/../backend"

if [ ! -d .venv ]; then
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
else
  source .venv/bin/activate
fi

echo "Dashboard will be available at http://localhost:8000"
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
