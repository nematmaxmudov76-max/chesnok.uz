from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, Session
import psycopg2
import uvicorn
from pydantic import BaseModel

print("All imports successful!")
print("Creating test app...")

app = FastAPI()
Base = declarative_base()


class TestModel(Base):
    __tablename__ = "test"
    id = Column(Integer, primary_key=True)
    name = Column(String)


class TestSchema(BaseModel):
    name: str


@app.get("/")
def read_root():
    return {"message": "All packages working!"}


print("✓ All packages imported successfully!")
