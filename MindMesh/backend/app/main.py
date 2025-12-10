import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, rooms, messages
from app.api import trending
from app.api import trending_ws
from app.api import messages_agent_integration

app = FastAPI(title="MindMesh Backend")

app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

app.include_router(auth.router)
app.include_router(rooms.router)
app.include_router(messages.router)
app.include_router(trending.router)
app.include_router(trending_ws.router)
app.include_router(messages_agent_integration.router)

if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=True)
