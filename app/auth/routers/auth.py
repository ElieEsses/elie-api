from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.exc import IntegrityError

import app.auth.repositories.auth as auth
from app.auth.models.models import AuthRequest, LoginResponse, UserResponse
from app.auth.services.dependencies import get_current_user_id
from app.auth.services.tokens import create_access_token
from app.shared.rate_limit import limiter
from app.config import config

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
@limiter.limit("3/hour")
def register(request: Request, body: AuthRequest) -> UserResponse:
    if not config.registration_enabled:
        raise HTTPException(
            status_code=403,
            detail="Registration is disabled",
        )
    try:
        return auth.register_user(body)
    except IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Unable to create account",
        )


@router.post("/login", response_model=LoginResponse)
@limiter.limit("5/minute")
def login(request: Request, body: AuthRequest) -> LoginResponse:
    user = auth.authenticate_user(body)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    return LoginResponse(access_token=create_access_token(user.id))


@router.get("/me", response_model=UserResponse)
def me(
    user_id: UUID = Depends(get_current_user_id),
) -> UserResponse:
    user = auth.get_user(user_id)

    if user is None:
        raise HTTPException(status_code=401, detail="Invalid user")

    return user
