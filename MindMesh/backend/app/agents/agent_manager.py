import asyncio
from typing import Dict, Any
from app.agents.llm_adapters.openai_adapter import OpenAIAdapter
from app.memory.redis_memory import RedisMemory
from app.services.redis_pubsub import RedisPubSub
from app.worker import celery_app

class AgentManager:
    def __init__(self):
        # Adapter can be swapped for Anthropic or local LLM
        self.adapter = OpenAIAdapter()
        self.memory = RedisMemory()
        self.pubsub = RedisPubSub()

    async def handle_incoming_message(self, room_id: str, message: str, user: str = None):
        # Decide whether to respond
        # Simple rule: if message contains "@agent" queue a response
        if "@agent" in message.lower():
            # Build context from short-term memory
            context = await self.memory.load_context(room_id, window=5)
            # queue a Celery task to call LLM (non-blocking)
            res = celery_enqueue_agent_task.delay(room_id, message, context, user or "anon")
            return {"queued": True, "task_id": res.id}
        return {"queued": False}

# Celery task wrapper for convenience
@celery_app.task(name="agent.enqueue")
def celery_enqueue_agent_task(room_id, message, context, user):
    # Use adapter synchronously inside worker process
    adapter = OpenAIAdapter()
    reply = adapter.generate_reply(room_id=room_id, message=message, context=context, user=user)
    # publish reply back to room channel via Redis pubsub (blocking)
    pub = RedisPubSub()
    # Note: publish expects async; for simplicity use a tiny async loop here
    import asyncio
    async def _pub():
        await pub.publish(f"room:{room_id}", reply)
    asyncio.run(_pub())
    # store reply into memory
    mem = RedisMemory()
    asyncio.run(mem.append_message(room_id, {"role":"agent","text":reply}))
    return {"reply": reply}
