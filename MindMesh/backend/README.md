MindMesh Backend — Phase 1 (Infra)

Run locally with docker-compose:
1) Copy .env.example to .env and edit values
2) docker-compose up --build

Local dev without docker:
- Set DATABASE_URL and REDIS_URL env vars
- python -m venv .venv
- source .venv/bin/activate
- pip install -r app/requirements.txt
- uvicorn app.main:app --reload
