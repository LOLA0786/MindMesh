FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y build-essential && apt-get clean

COPY app/requirements.txt /app/
RUN pip install --no-cache-dir -r app/requirements.txt

COPY app/ /app/app/

CMD ["celery", "-A", "app.worker.celery_app", "worker", "--loglevel=INFO"]
