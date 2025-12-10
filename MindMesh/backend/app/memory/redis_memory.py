import os, json, asyncio
import aioredis

REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')

class RedisMemory:
    def __init__(self):
        self._redis = None

    async def _get(self):
        if self._redis is None:
            self._redis = await aioredis.from_url(REDIS_URL, decode_responses=True)
        return self._redis

    async def append_message(self, room_id: str, message: dict):
        r = await self._get()
        key = f"mem:room:{room_id}"
        await r.rpush(key, json.dumps(message))
        # trim to last 200 messages
        await r.ltrim(key, -200, -1)

    async def load_context(self, room_id: str, window: int = 10):
        r = await self._get()
        key = f"mem:room:{room_id}"
        vals = await r.lrange(key, -window, -1)
        return [json.loads(v) for v in vals] if vals else []
