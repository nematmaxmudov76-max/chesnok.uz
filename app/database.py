import os
from typing import Annotated

from fastapi import Depends

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session
from app.config import settings

load_dotenv()


DB_URL = f"postgresql+psycopg2://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

engine = create_engine(DB_URL, echo=True)

SessionLocal = sessionmaker(
    bind=engine, autocommit=False, autoflush=False, class_=Session
)


class Base(DeclarativeBase):
    pass


# generator / dependicity ingection
def get_db():
    try:
        session = SessionLocal()
        yield session
    finally:
        session.close()


db_dep = Annotated[Session, Depends(get_db)]
