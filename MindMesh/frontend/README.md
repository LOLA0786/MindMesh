MindMesh Frontend (Phase 4)

Run locally:
1. Install Node 18+
2. cd MindMesh/frontend
3. npm install
4. npm run dev

Notes:
- The frontend proxies /api/* to the backend assumed at same origin. For local dev, run backend on port 8000 and start frontend with `PORT=3000` (Next dev).
- WebSocket path in ChatPanel assumes backend WebSocket endpoint `/ws_agent/{room}`. Adjust host/port if backend runs elsewhere.
