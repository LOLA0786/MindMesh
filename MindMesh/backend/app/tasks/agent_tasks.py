from app.worker import celery_app
from app.agents.llm_adapters.openai_adapter import OpenAIAdapter
from app.services.redis_pubsub import RedisPubSub
from app.memory.redis_memory import RedisMemory
import asyncio

@celery_app.task(name='agent.generate_and_publish')
def generate_and_publish(room_id, message, user='anon'):
    adapter = OpenAIAdapter()
    mem = RedisMemory()
    # load last context synchronously (using small event loop)
    context = []
    try:
        context = asyncio.run(mem.load_context(room_id, window=8))
    except Exception:
        context = []
    reply = adapter.generate_reply(room_id=room_id, message=message, context=context, user=user)
    # store into memory
    try:
        asyncio.run(mem.append_message(room_id, {'role':'agent','text':reply}))
    except Exception:
        pass
    # publish to room channel
    pub = RedisPubSub()
    try:
        asyncio.run(pub.publish(f"room:{room_id}", reply))
    except Exception:
        pass
    return {'reply': reply}
