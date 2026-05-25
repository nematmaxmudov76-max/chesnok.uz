from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from enum import Enum
from typing import Annotated
from app.models import User
from app.database import db_dep
from app.schemas.user import UserCreateRequest, UserListResponse, UserUpdateRequest


router = APIRouter(prefix="/users", tags=["Users"])


class UserType(str, Enum):
    USER = "user"
    ADMIN = "admin"
    JOURNALIST = "journalist"


@router.get("/type/{user_type}/")
async def get_user_type(type: UserType):
    return {"user_type:": type}


# query param
@router.get("/", response_model=list[UserListResponse])
async def get_users(session: db_dep, is_active: bool | None = None):
    stmt = select(User)

    if is_active is not None:
        stmt = stmt.where(User.is_active == is_active)

    stmt = stmt.order_by(User.created_at.desc())
    res = session.execute(stmt)
    return res.scalars().all()


# path param
@router.get("/{email}/", response_model=list[UserListResponse])
async def get_user(session: db_dep, email: str):
    stmt = select(User).where(User.email.ilike(f"%{email}%"))
    res = session.execute(stmt)
    user = res.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.post("/create/")
async def user_create(session: db_dep, create_data: UserCreateRequest):
    user = User(
        email=create_data.email,
        password_hash=create_data.password_hash,
        first_name=create_data.first_name,
        last_name=create_data.last_name,
        bio=create_data.bio,
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return user


@router.post("/create_hash/")
async def user_create_hash(session: db_dep, create_data: UserCreateRequest):
    user = User(
        email=create_data.email,
        password_hash=create_data.password_hash,
        first_name=create_data.first_name,
        last_name=create_data.last_name,
        bio=create_data.bio,
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return user


@router.put("/")
async def user_put(session: db_dep, users_id: int, update_data: UserUpdateRequest):
    stmt = select(User).where(User.id == users_id)
    res = session.execute(stmt)
    user = res.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if update_data.email is not None:
        user.email = update_data.email
    if update_data.password_hash is not None:
        user.password_hash = update_data.password_hash
    if update_data.first_name is not None:
        user.first_name = update_data.first_name
    if update_data.last_name is not None:
        user.last_name = update_data.last_name
    if update_data.is_active is not None:
        user.is_active = update_data.is_active
    if update_data.is_superuser is not None:
        user.is_superuser = update_data.is_superuser
    if update_data.is_staff is not None:
        user.is_staff = update_data.is_staff

    session.commit()
    session.refresh(user)

    return user


@router.patch("/")
async def user_patch(session: db_dep, users_id: int, update_data: UserUpdateRequest):
    stmt = select(User).where(User.id == users_id)
    res = session.execute(stmt)
    user = res.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if update_data.email is not None:
        user.email = update_data.email
    if update_data.password_hash is not None:
        user.password_hash = update_data.password_hash
    if update_data.first_name is not None:
        user.first_name = update_data.first_name
    if update_data.last_name is not None:
        user.last_name = update_data.last_name
    if update_data.is_active is not None:
        user.is_active = update_data.is_active
    if update_data.is_superuser is not None:
        user.is_superuser = update_data.is_superuser
    if update_data.is_staff is not None:
        user.is_staff = update_data.is_staff

    session.commit()
    session.refresh(user)

    return user


@router.delete("/", status_code=204)
async def user_delete(session: db_dep, users_id: int):
    stmt = select(User).where(User.id == users_id)
    res = session.execute(stmt)
    user = res.scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    session.delete(user)
    session.commit()
