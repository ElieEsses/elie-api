from uuid import UUID

from sqlalchemy import select

from app.auth.db.db_models import User
from app.auth.models.models import AuthRequest, UserResponse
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
