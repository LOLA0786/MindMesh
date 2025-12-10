from fastapi import Depends, HTTPException, status
from jose import jwt, JWTError
from app.core.config import SECRET_KEY

def get_current_user(token: str = None):
    if not token:
        raise HTTPException(status_code=401, detail="Missing token")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        sub = payload.get("sub")
        return {"username": sub}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
