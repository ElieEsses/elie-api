from datetime import datetime, timedelta, timezone
from uuid import UUID

import jwt

from app.config import config

ACCESS_TOKEN_EXPIRATION_MINUTES = 45
ALGORITHM = "HS256"
ISSUER = "elie-api"


def create_access_token(user_id: UUID) -> str:
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(minutes=ACCESS_TOKEN_EXPIRATION_MINUTES),
        "iss": ISSUER,
    }

    return jwt.encode(payload, config.jwt_secret, algorithm=ALGORITHM)


def verify_access_token(token: str) -> UUID:
    payload = jwt.decode(
        token,
        config.jwt_secret,
        algorithms=[ALGORITHM],
        issuer=ISSUER,
        options={
            "require": ["sub", "iat", "exp", "iss"],
        },
    )

    return UUID(payload["sub"])
