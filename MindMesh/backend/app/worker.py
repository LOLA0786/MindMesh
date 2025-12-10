from celery import Celery
import os

CELERY_BROKER = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/1")
CELERY_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/2")

celery_app = Celery("mindmesh_worker", broker=CELERY_BROKER, backend=CELERY_BACKEND)

@celery_app.task
def example_agent_task(room_id, message):
    # placeholder for where you'd call LLMs or other services
    # For now, just echo
    return {"room_id": room_id, "reply": f"[agent echo] {message}"}
