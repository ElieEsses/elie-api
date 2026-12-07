import hashlib
import secrets
from datetime import datetime, timedelta, timezone
from uuid import UUID

from sqlalchemy import select

from app.auth.db_models import AuthSession, User
from app.auth.schemas import AuthRequest, UserResponse
from app.auth.services.passwords import hash_password, verify_password
from app.shared.database import get_session


def register_user(request: AuthRequest) -> UserResponse:
    user = User(
        email=request.email.lower(),
        password_hash=hash_password(request.password),
    )

    with get_session() as session:
        session.add(user)
        session.commit()
        session.refresh(user)

        return UserResponse.model_validate(user)


def authenticate_user(request: AuthRequest) -> UserResponse | None:
    with get_session() as session:
        user = session.scalar(select(User).where(User.email == request.email.lower()))

        if user is None:
            return None

        if not verify_password(request.password, user.password_hash):
            return None

        return UserResponse.model_validate(user)


def get_user(user_id: UUID) -> UserResponse | None:
    with get_session() as session:
        user = session.get(User, user_id)

        if user is None:
            return None

        return UserResponse.model_validate(user)


def create_auth_session(user_id: UUID) -> str:
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    with get_session() as db:
        db.add(
            AuthSession(
                token_hash=token_hash,
                user_id=user_id,
                expires_at=datetime.now(timezone.utc) + timedelta(days=30),
            )
        )
        db.commit()

    return token


def get_session_user_id(token: str) -> UUID | None:
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    with get_session() as db:
        session = db.get(AuthSession, token_hash)
        if session is None or session.expires_at <= datetime.now(timezone.utc):
            return None
        return session.user_id


def delete_auth_session(token: str) -> None:
    token_hash = hashlib.sha256(token.encode()).hexdigest()

    with get_session() as db:
        session = db.get(AuthSession, token_hash)
        if session is not None:
            db.delete(session)
            db.commit()
