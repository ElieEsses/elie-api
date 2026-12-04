import secrets
from uuid import UUID

from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader, HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import InvalidTokenError

from app.auth.services.tokens import verify_access_token
from app.config import config

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> UUID:
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Missing access token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        return verify_access_token(credentials.credentials)
    except (InvalidTokenError, ValueError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
            headers={"WWW-Authenticate": "Bearer"},
        )


bearer_scheme = HTTPBearer()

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
