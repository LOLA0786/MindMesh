MindMesh Agent Engine (Phase 2)

Components:
- agent_manager.py : top-level orchestrator
- llm_adapters/openai_adapter.py : placeholder adapter for LLMs
- memory/redis_memory.py : short-term room memory (Redis)
- tasks/agent_tasks.py : Celery tasks that call adapters and publish to Redis pubsub

Usage:
- Ensure REDIS_URL is set and Redis is reachable.
- Workers run via celery: `celery -A app.worker.celery_app worker --loglevel=info`
- Messages containing '@agent' will queue an agent job and the worker will publish the reply to 'room:<id>' channel.
