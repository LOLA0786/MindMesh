from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db.session import AsyncSessionLocal
from app.db.models import Room
from sqlalchemy.future import select

router = APIRouter(prefix='/rooms', tags=['rooms'])

class RoomCreate(BaseModel):
    name: str
    topic: str = None
    mood: str = None

@router.post("/")
async def create_room(payload: RoomCreate):
    async with AsyncSessionLocal() as session:
        room = Room(name=payload.name, topic=payload.topic, mood=payload.mood)
        session.add(room)
        await session.commit()
        await session.refresh(room)
        return {"room": {"id": room.id, "name": room.name}}

@router.get("/")
async def list_rooms():
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(Room))
        rooms = res.scalars().all()
        return {"rooms": [{"id": r.id, "name": r.name, "topic": r.topic, "mood": r.mood} for r in rooms]}
