from app.worker import celery_app
from app.services.redis_stream import RedisStream
from app.trending.pipeline import TrendingPipeline
from app.db.session import AsyncSessionLocal
from app.db.models import TrendingLog
import asyncio
import time

@celery_app.task(name="trending.process")
def process_trending():
    '''
    Periodic task: reads recent messages from Redis Stream, extracts keywords/mood,
    stores results into Postgres TrendingLog table.
    '''
    pipeline = TrendingPipeline()
    stream = RedisStream()

    async def _run():
        # Read stream
        entries = []
        try:
            entries = await stream.read("mm_stream")  # blocking read
        except Exception as e:
            print("Stream read error:", e)

        if not entries:
            return

        for stream_name, msgs in entries:
            for msg_id, data in msgs:
                text = data.get(b"text", b"").decode()
                room = data.get(b"room", b"0").decode()

                result = pipeline.process_message(text)
                async with AsyncSessionLocal() as session:
                    log = TrendingLog(
                        room_id=int(room),
                        message=text,
                        ts=int(time.time())
                    )
                    session.add(log)
                    await session.commit()

    asyncio.run(_run())
    return {"status": "done"}
