from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.security import DEMO_USERNAME, DEMO_PASSWORD, create_access_token

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(data: LoginRequest):
    if data.username != DEMO_USERNAME or data.password != DEMO_PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {"access_token": create_access_token(data.username), "token_type": "bearer"}
