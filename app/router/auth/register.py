import secrets

from fastapi.responses import JSONResponse
from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.database import db_dep
from app.models import User
from app.schemas.auth import (
    UserRegisterRequest,
    UserRegisterResponse,
)
from app.utils import hash_password, send_email, redis_client

router = APIRouter(prefix="/register", tags=["Auth"])


@router.post("/", response_model=UserRegisterResponse)
async def register_user(db: db_dep, data: UserRegisterRequest):
    stmt = select(User).where(User.email == data.email)
    res = (db.execute(stmt)).scalars().first()

    if res:
        raise HTTPException(status_code=400, detail="user allaqachon mavjud")

    user = User(
        email=data.email, password_hash=hash_password(data.password), is_active=False
    )

    secret_code = secrets.token_hex(16)
    send_email(
        data.email, "Email confirmation", f"your confirmation code {secret_code}"
    )
    redis_client.setex(secret_code, 120, user.email)
    """ 
    redis -> secret_code ni ramda 120 sekkund saqlaydi va shu vaqt ichida verify qilish kerak user
    """

    stmt = select(User)
    exist_user = db.execute(stmt).scalars().first()

    if not exist_user:
        user.is_active = True
        user.is_staff = True
        user.is_superuser = True
    # birinchi post qilingan odam -> is_staff = true, is_superuser = true
    if exist_user and not exist_user.is_active:
        user.is_active = True
    # agar user allaqachon mavjud bo'lsa va u faollashtirilmagan bo'lsa, uni faollashtirish

    db.add(user)
    db.commit()

    return JSONResponse(
        status_code=201,
        content={
            "message": "User registered successfully. Please check your email for confirmation."
        },
    )


@router.post("verify-email/{secret_code}/", response_model=UserRegisterResponse)
async def verify_register(sessoin: db_dep, secret_code: str):
    email = redis_client.get(secret_code)

    if not email:
        raise HTTPException(status_code=400, detail="Invalid code")

    stmt = select(User).where(User.email == email.decode("utf-8"))
    user = sessoin.execute(stmt).scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="user not found")

    user.is_active = True
    sessoin.commit()

    return JSONResponse(
        status_code=200, content={"message": "User register successfully"}
    )
