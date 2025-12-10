from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from app.db.session import AsyncSessionLocal
from app.db.models import Message, Room
from app.services.redis_pubsub import RedisPubSub
import json

router = APIRouter()
pubsub = RedisPubSub()

@router.websocket("/ws/{room_id}")
async def websocket_room(websocket: WebSocket, room_id: str):
    await websocket.accept()
    channel = f"room:{room_id}"
    sub = await pubsub.subscribe(channel)
    try:
        while True:
            data = await websocket.receive_text()
            # persist
            async with AsyncSessionLocal() as session:
                m = Message(room_id=int(room_id), content=data)
                session.add(m)
                await session.commit()
            # publish
            await pubsub.publish(channel, json.dumps({"message": data}))
            # send ack
            await websocket.send_text("ok")
    except WebSocketDisconnect:
        await pubsub.unsubscribe(channel)
