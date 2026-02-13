import secrets

from fastapi import APIRouter, HTTPException, Response
from sqlalchemy import select
from app.database import db_dep
from app.schemas.user import UserLoginRequest, UserProfileResponse
from app.models import User


router = APIRouter(prefix="/session", tags=["Session"])

@router.post("/login/", status_code=200)
async def login(session:db_dep, login_data:UserLoginRequest, response:UserProfileResponse):
    stmt = select(User).where(User.email == login_data.email)
    res = session.execute(stmt)
    