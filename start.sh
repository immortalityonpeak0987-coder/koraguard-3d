#!/usr/bin/env bash
set -e
echo "===================================================="
echo "  KORAGUARD 3D - Global Winter Fog Radar Launcher"
echo "===================================================="

if [ -f ".env" ]; then
  export $(grep -v '^#' .env | xargs)
fi

if [ -z "$GEMINI_API_KEY" ]; then
  read -p "Paste your free Google AI Studio GEMINI_API_KEY: " GEMINI_API_KEY
  echo "GEMINI_API_KEY=$GEMINI_API_KEY" > .env
  export GEMINI_API_KEY
fi

pip3 install -q -r backend/requirements.txt
(cd backend && uvicorn main:app --reload --port 8000) &
(cd frontend && python3 -m http.server 3000) &

sleep 4
if command -v open >/dev/null 2>&1; then
  open http://127.0.0.1:3000
elif command -v xdg-open >/dev/null 2>&1; then
  xdg-open http://127.0.0.1:3000
fi

echo "KoraGuard 3D is LIVE at http://127.0.0.1:3000 (Press Ctrl+C to stop)"
wait
