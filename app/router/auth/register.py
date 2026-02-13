from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.database import db_dep
from app.models import User
from app.schemas.auth import (
    UserRegisterRequest, 
    UserRegisterResponse,
)
from app.utils import hash_password

router = APIRouter(prefix="/register", tags=["Auth"])


@router.post("/register/", response_model=UserRegisterResponse)
async def register_user(db: db_dep, data: UserRegisterRequest):
    stmt = select(User).where(User.email == data.email)
    res = db.execute(stmt)
    user = res.scalar_one_or_none()

    if user:
        raise HTTPException(status_code=400, detail="user allaqachon mavjud")

    user = User(email=data.email, password_hash=hash_password(data.password))

    # birinchi post qilingan odam -> is_staff = true, is_superuser = true
    stmt = select(User)
    exist_user = db.execute(stmt).scalars().first()

    if not exist_user:
        user.is_staff = True
        user.is_superuser = True

    db.add(user)
    db.commit()
    db.refresh(user)

    return user
