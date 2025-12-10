from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.db.session import AsyncSessionLocal
from app.db.models import User
from app.core.security import hash_password, create_access_token
from sqlalchemy.future import select

router = APIRouter(prefix='/auth', tags=['auth'])

class RegisterSchema(BaseModel):
    username: str
    password: str

@router.post("/register")
async def register(payload: RegisterSchema):
    async with AsyncSessionLocal() as session:
        q = await session.execute(select(User).filter_by(username=payload.username))
        if q.scalars().first():
            raise HTTPException(400, "username exists")
        user = User(username=payload.username, hashed_password=hash_password(payload.password))
        session.add(user)
        await session.commit()
        token = create_access_token(user.username)
        return {"access_token": token}

class LoginSchema(BaseModel):
    username: str
    password: str

@router.post("/login")
async def login(payload: LoginSchema):
    async with AsyncSessionLocal() as session:
        res = await session.execute(select(User).filter_by(username=payload.username))
        user = res.scalars().first()
        if not user:
            raise HTTPException(400, "invalid credentials")
        from app.core.security import verify_password
        if not verify_password(payload.password, user.hashed_password):
            raise HTTPException(400, "invalid credentials")
        token = create_access_token(user.username)
        return {"access_token": token}
