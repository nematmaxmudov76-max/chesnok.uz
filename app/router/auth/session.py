import secrets

from fastapi import APIRouter, HTTPException, Response
from sqlalchemy import select, delete
from datetime import datetime, timezone, timedelta
from app.database import db_dep
from app.schemas import UserLoginRequest, UserProfileResponse, SessionTokenResponse
from app.models import User, UserSessionToken
from app.utils import verify_password
from app.config import settings
from app.dependens import session_auth_dep


router = APIRouter(prefix="/session", tags=["Session"])


@router.post("/login/", status_code=200)
async def login(
    session: db_dep, login_data: UserLoginRequest, response: UserProfileResponse
):
    stmt = select(User).where(User.email == login_data.email)
    res = session.execute(stmt)
    user = res.scalars().first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(login_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credential")

    sessionId = secrets.token_urlsafe(32)

    stmt = delete(UserSessionToken).where(UserSessionToken.users_id == user.id)
    session.execute(stmt)
    session.flush()

    new_sessoin = UserSessionToken(
        token=sessionId,
        users_id=user.id,
        expires_at=datetime.now(timezone.utc)
        + timedelta(days=settings.SESSION_EXPIRE_DAYS),
    )

    session.add(new_sessoin)
    session.commit()
    session.refresh(new_sessoin)
    response.set_cookie(
        key="sessionId",
        value=sessionId,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=settings.SESSION_EXPIRE_DAYS * 24 * 60 * 60,
    )


@router.get("/profile/", response_model=UserProfileResponse)
async def profile(session: db_dep, current_user: session_auth_dep):
    return current_user
