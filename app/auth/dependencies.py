import secrets
from uuid import UUID

from fastapi import Depends, HTTPException, Request
from fastapi.security import APIKeyHeader, HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import InvalidTokenError

from app.auth.repository import get_session_user_id
from app.config import config

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user_id(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> UUID:
    token = (
        credentials.credentials if credentials else request.cookies.get("access_token")
    )

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Missing access token",
        )

    try:
        user_id = get_session_user_id(token)
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid or expired session")
        return user_id
    except (InvalidTokenError, ValueError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
        )


internal_key_scheme = APIKeyHeader(
    name="X-Internal-API-Key",
    scheme_name="InternalAPIKey",
    auto_error=False,
)


def verify_internal_api_key(
    key: str | None = Depends(internal_key_scheme),
):
    if key is None or not secrets.compare_digest(key, config.internal_api_key):
        raise HTTPException(
            status_code=401,
            detail="Invalid internal API key",
        )
