import os


from dotenv import load_dotenv
from sqlalchemy import create_engine
from dotenv import load_dotenv
from sqlalchemy.orm import  sessionmaker, DeclarativeBase


load_dotenv()

DB_USER=os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_URL = f"postgres + psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

class Base(DeclarativeBase):
    pass


#generator / dependicity ingection
def get_db():
    try:
        session = SessionLocal()
        yield session
    finally:
        session.close()
        
