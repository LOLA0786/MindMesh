import aioredis
import os
import json

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

class RedisStream:
    def __init__(self):
        self._redis = None

    async def _get(self):
        if self._redis is None:
            self._redis = await aioredis.from_url(REDIS_URL)
        return self._redis

    async def add_message(self, stream_name: str, message: dict):
        r = await self._get()
        return await r.xadd(stream_name, message)

    async def read(self, stream_name: str, last_id="$"):
        r = await self._get()
        return await r.xread({stream_name: last_id}, block=0)
