from fastapi import APIRouter, HTTPException
from sqlalchemy import select

from app.models import User
from app.database import db_dep
from app.schemas import  UserCreateRequest, UserListResponse, UserUpdateRequest
from app.utils import generate_slug


router = APIRouter(prefix="/users", tags= "Users")

@router.get("/", response_model=UserCreateRequest)
async def get_users(session:db_dep, is_active:bool | None = None):
    stmt = select(User)

    if is_active is not None:
        stmt = stmt.where(User.is_active == is_active)

    stmt = stmt.order_by(User.create_at.desc())
    res = session.execute(stmt)
    return res.scalar().all()

@router.get("/{email}/", response_model=UserCreateRequest)
async def get_user(session:db_dep, email:int):
    stmt = select(User).where(User.email.ilike(f"%{email}%"))
    res = session.execute(stmt)
    user = res.scalar().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not fount")

    return user

@router.post("/create/")
async def user_create(session:db_dep, create_data:UserCreateRequest):
    user = User(
        email = create_data.email,
        password_hash = create_data.password_hash,
        first_name = create_data.first_name,
        last_name = create_data.last_name,
        bio = create_data.bio,
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return user

@router.put("/")
async def user_update(session:db_dep, user_id:int, update_data:UserUpdateRequest):
    stmt = select(User).where(User.id == user_id)
    res = session.execute(stmt)
    user = res.scalar().first()

    if not user:
        HTTPException(status_code=404, detail="User not found")

    if update_data.email:
        user.email = update_data.email

    if update_data.password_hash:
        user.password_hash = update_data.password_hash
    
    if update_data.first_name:
        user.first_name = update_data.firs_name

    if update_data.last_name:
        user.last_name = update_data.last_name

    if update_data.bio:
        user.bio = update_data.bio

    session.commit()
    session.refresh(user)

    return user

@router.patch("/")
async def user_update(session:db_dep, user_id:int, update_data:UserUpdateRequest):
    stmt = select(User).where(User.id == user_id)
    res = session.execute(stmt)
    user = res.scalar().first()

    if not user:
        HTTPException(status_code=404, detail="User not found")

    if update_data.email:
        user.email = update_data.email

    if update_data.password_hash:
        user.password_hash = update_data.password_hash
    
    if update_data.first_name:
        user.first_name = update_data.firs_name

    if update_data.last_name:
        user.last_name = update_data.last_name

    if update_data.bio:
        user.bio = update_data.bio

    session.commit()
    session.refresh(user)

    return user

@router.delete("/", status_code=204)
async def user_delete(session:db_dep, user_id:int):
    stmt = select(User).where(User.id == user_id)
    res = session.execute(stmt)
    user = res.scalar().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    session.delete(user)
    session.commit()
    
