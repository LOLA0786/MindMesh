from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.redis_pubsub import RedisPubSub
from app.tasks.agent_tasks import generate_and_publish

router = APIRouter()

@router.websocket("/ws_agent/{room_id}")
async def websocket_room_agent(websocket: WebSocket, room_id: str):
    await websocket.accept()
    pub = RedisPubSub()
    sub = await pub.subscribe(f"room:{room_id}")
    try:
        while True:
            msg = await websocket.receive_text()
            # when user sends a message, persist/publish (existing logic) and also detect @agent
            if "@agent" in msg.lower():
                # queue background agent generation
                generate_and_publish.delay(room_id, msg, "web-user")
            # echo ack
            await websocket.send_text("sent")
    except WebSocketDisconnect:
        await pub.unsubscribe(f"room:{room_id}")
