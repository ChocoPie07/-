from __future__ import annotations

from contextlib import contextmanager
from typing import Generator

from sqlmodel import SQLModel, Session, create_engine, select


DATABASE_URL = "sqlite:///./app.db"


engine = create_engine(
    DATABASE_URL,
    echo=False,
    connect_args={"check_same_thread": False},
)


def init_database() -> None:
    from . import models  # noqa: F401 - ensure models are imported for table creation
    from .seed import seed_if_empty

    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        seed_if_empty(session)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session

