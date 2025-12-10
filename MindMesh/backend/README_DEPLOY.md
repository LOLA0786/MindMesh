# MindMesh Backend Deployment (Railway)

## Services required:
- Backend (this Dockerfile)
- Celery Worker (celery.Dockerfile)
- Postgres (Railway)
- Redis (Railway)

Railway automatically injects:

- DATABASE_URL
- REDIS_URL

## Deploy Steps:
1. Go to Railway → New Project → Deploy from GitHub.
2. Select MindMesh repository.
3. Add a new service → Choose backend folder with Dockerfile.
4. Add another service → Choose celery.Dockerfile inside backend/.
5. Add Postgres.
6. Add Redis.
7. Railway will connect dependency variables automatically.

Backend starts automatically at PORT=8000.
