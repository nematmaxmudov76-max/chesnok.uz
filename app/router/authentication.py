# from fastapi import APIRouter, HTTPException,  Header
# from sqlalchemy import select
# from app.models import User
# from app.database import db_dep
# from typing import Annotated

# router = APIRouter(prefix="/auth", tags=["Authentication"])

# SECERT_TOKEN = "SECRET_TOKEN"


# #AUTHENTICATION -> tizimga token orqali kirish

# @router.get("/protected/")
# async def protected_api(db:db_dep, email: str, X_chesnok_token:Annotated[str | None, Header()] = None):
#     if not X_chesnok_token:
#         raise HTTPException(status_code=401, detail="token mavjud emas")

#     if X_chesnok_token != SECERT_TOKEN:
#         raise HTTPException(status_code=401, detail="Noto'g'ri token kiritildi")

#     stmt = select(User).where(User.email == email)
#     res = db.execute(stmt)
#     user = res.scalar().first()

#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     return user


# #AUTHORIZATION -> tizimga kirgan foydalanuvchining huquqlarini tekshirish

# @router.get("/protected/only_admin/")
# async def protected_admin(db:db_dep, emial:str, X_chesnok_token:Annotated[str | None, Header()] = None):
#     if not X_chesnok_token:
#         raise HTTPException(status_code=401, detail="token mavjud emas")

#     if X_chesnok_token != SECERT_TOKEN:
#         raise HTTPException(status_code=401, detail="Noto'g'ri token kiritildi")

#     stmt = select(User).where(User.email == emial)
#     res = db.execute(stmt)
#     user = res.scalar().first()

#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     if not user.is_superuser:
#         raise HTTPException(status_code=403, detail="Sizga ruxsat berilmagan")

#     return user
