import aioredis
import os, asyncio

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

class RedisPubSub:
    def __init__(self):
        self._redis = None

    async def _get_redis(self):
        if self._redis is None:
            self._redis = await aioredis.from_url(REDIS_URL)
        return self._redis

    async def publish(self, channel: str, message: str):
        r = await self._get_redis()
        await r.publish(channel, message)

    async def subscribe(self, channel: str):
        r = await self._get_redis()
        sub = r.pubsub()
        await sub.subscribe(channel)
        return sub

    async def unsubscribe(self, channel: str):
        r = await self._get_redis()
        sub = r.pubsub()
        await sub.unsubscribe(channel)
