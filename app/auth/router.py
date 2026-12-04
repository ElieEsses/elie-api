import logging
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from sqlalchemy.exc import IntegrityError

import app.auth.repository as auth
from app.auth.dependencies import get_current_user_id
from app.auth.schemas import AuthRequest, UserResponse
from app.auth.services.tokens import create_access_token
from app.config import config
from app.shared.rate_limit import limiter

logger = logging.getLogger(__name__)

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


@router.post("/login", response_model=UserResponse)
@limiter.limit("5/minute")
def login(request: Request, response: Response, body: AuthRequest) -> UserResponse:
    logger.info(
        "Login attempt: email=%s, ip=%s",
        body.email,
        request.client.host if request.client else "unknown",
    )
    user = auth.authenticate_user(body)

    print("Client:", request.client)
    print("Real IP:", request.headers.get("x-real-ip"))

    if user is None:
        logger.warning("Login failed: email=%s", body.email)
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    token = create_access_token(user.id)

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=config.env == "prod",
        samesite="lax",
        max_age=45 * 60,
        path="/",
    )

    return user


@router.get("/me", response_model=UserResponse)
def me(
    user_id: UUID = Depends(get_current_user_id),
) -> UserResponse:
    user = auth.get_user(user_id)

    if user is None:
        raise HTTPException(status_code=401, detail="Invalid user")

    return user


@router.post("/logout", status_code=204)
def logout(response: Response) -> None:
    response.delete_cookie(
        key="access_token",
        path="/",
    )
