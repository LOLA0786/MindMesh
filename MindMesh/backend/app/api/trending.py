from fastapi import APIRouter
from sqlalchemy.future import select
from app.db.session import AsyncSessionLocal
from app.db.models import TrendingLog
from app.trending.keywords import extract_keywords

router = APIRouter(prefix="/trending", tags=["trending"])

@router.get("/top")
async def top_trending(limit: int = 20):
    async with AsyncSessionLocal() as session:
        res = await session.execute(
            select(TrendingLog).order_by(TrendingLog.id.desc()).limit(limit)
        )
        logs = res.scalars().all()
        return [
            {"id": l.id, "room": l.room_id, "msg": l.message, "ts": l.ts}
            for l in logs
        ]

@router.get("/keywords")
async def trending_keywords():
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(TrendingLog))
        logs = res.scalars().all()
        all_text = " ".join([l.message for l in logs])
        return {"keywords": extract_keywords(all_text)}
