.PHONY: run migrate alembic-init

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

alembic-init:
	alembic init app/alembic

migrate:
	alembic revision --autogenerate -m "autogen"
	alembic upgrade head
