from contextlib import contextmanager

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

from app.config import config

engine = create_engine(config.db_connection_string)


class Base(DeclarativeBase):
    pass


@contextmanager
def get_session():
    with Session(engine) as session:
        yield session
