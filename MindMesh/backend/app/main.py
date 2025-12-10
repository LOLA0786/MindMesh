
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="MindMesh MVP")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

rooms = {}

@app.get("/")
def root():
    return {"message": "MindMesh backend running"}

@app.websocket("/ws/{room}")
async def ws_room(websocket: WebSocket, room: str):
    await websocket.accept()
    rooms.setdefault(room, []).append(websocket)

    try:
        while True:
            msg = await websocket.receive_text()
            for conn in rooms[room]:
                if conn != websocket:
                    await conn.send_text(msg)
    except WebSocketDisconnect:
        rooms[room].remove(websocket)
