from celery import Celery
import os

CELERY_BROKER = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/1")
CELERY_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/2")

celery_app = Celery("mindmesh_worker", broker=CELERY_BROKER, backend=CELERY_BACKEND)

# configure with simple settings (optional)
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
)
