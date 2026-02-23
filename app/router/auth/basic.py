from fastapi import APIRouter

from app.dependens import current_user_basic_dep
from app.database import db_dep
from app.schemas import (
    UserProfileResponse,
    UserProfileUpdateRequest,
)

router = APIRouter(prefix="/basic", tags=["Auth"])


# @router.post("/login/")
# async def login_user(
#     db: db_dep, credentials: Annotated[HTTPBasicCredentials, Depends(HTTPBasic())]
# ):
#     stmt = select(User).where(User.email == credentials.username)
#     res = db.execute(stmt)
#     user = res.scalars().first()

#     if not user:
#         raise HTTPException(status_code=404, detail="User not found")

#     if not verify_password(credentials.password, user.password_hash):
#         raise HTTPException(status_code=401, detail="Noto'g'ri parol kiritildi")

#     return user


@router.get("/profile/", response_model=UserProfileResponse)
async def user_profile(db: db_dep, current_user: current_user_basic_dep):
    return current_user


@router.put("/profile/update/", response_model=UserProfileResponse)
async def user_profile_update(
    db: db_dep,
    current_user: current_user_basic_dep,
    update_data: UserProfileUpdateRequest,
):
    for attr, value in update_data.model_dump(exclude_unset=True).items():
        setattr(current_user, attr, value)

    db.commit()
    db.refresh(current_user)

    return current_user


@router.delete("/profile/delete/ ", status_code=204)
async def profile_delete(db: db_dep, current_user: current_user_basic_dep):
    current_user.is_active = False
    current_user.is_deleted = True
    current_user.deleted_email = current_user.email
    current_user.email = None

    db.commit()
