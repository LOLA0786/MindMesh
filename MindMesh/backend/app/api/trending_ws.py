from fastapi import APIRouter, WebSocket
from app.services.redis_pubsub import RedisPubSub

router = APIRouter()

@router.websocket("/ws/trending")
async def trending_ws(websocket: WebSocket):
    await websocket.accept()
    pubsub = RedisPubSub()
    sub = await pubsub.subscribe("trending:feed")
    try:
        while True:
            # Whenever Celery publishes trending updates, forward to client
            msg = await websocket.receive_text()
            await websocket.send_text("listening")
    except Exception:
        await pubsub.unsubscribe("trending:feed")
