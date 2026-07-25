from fastapi import APIRouter, HTTPException

from app.security.auth import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

from app.core.config import settings

ADMIN_USERNAME = settings.ADMIN_USERNAME

ADMIN_PASSWORD = settings.ADMIN_PASSWORD


@router.post("/login")
def login(username: str, password: str):

    if username != ADMIN_USERNAME or password != ADMIN_PASSWORD:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {"sub": username}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }