from sqlmodel import create_engine, Session, SQLModel
from src.core.config import settings


if settings.POSTGRES_USER and settings.POSTGRES_PASSWORD and settings.POSTGRES_SERVER and settings.POSTGRES_DB:
    DATABASE_URL = (
        f"postgresql://{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}@"
        f"{settings.POSTGRES_SERVER}:{settings.POSTGRES_PORT or 5432}/"
        f"{settings.POSTGRES_DB}"
    )
    engine = create_engine(DATABASE_URL, echo=True)
else:
    DATABASE_URL = settings.DATABASE_URL
    # The `connect_args` is needed only for SQLite.
    # It's not needed for other databases.
    connect_args = {"check_same_thread": False}
    engine = create_engine(DATABASE_URL, echo=True, connect_args=connect_args)


def get_session():
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
