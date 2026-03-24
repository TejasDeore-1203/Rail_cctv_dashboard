from fastapi import APIRouter
from app.auth.jwt_handler import create_access_token

router = APIRouter()

@router.post("/api/login")
def login():
    user = {"user_id": 1, "role": "admin"}

    token = create_access_token(user)

    return {
        "success": True,
        "message": "Login successful",
        "access_token": token
    }