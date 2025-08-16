from typing import Any

from sqlmodel import Session, SQLModel, create_engine

from app.config import settings

engine: Any = create_engine(
    settings.sqlite_url, echo=False, connect_args={"check_same_thread": False}
)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(engine)


def init_db() -> None:
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        # session.add_all([])  # Add initial data if needed
        session.commit()


def get_session() -> Any:
    with Session(engine) as session:
        yield session
