from typing import Annotated
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, Cookie
from fastapi.security import HTTPBasicCredentials, HTTPBasic
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from app.models import User, UserSessionToken
from app.database import db_dep
from app.utils import verify_password

basic_auth_dep = Annotated[HTTPBasicCredentials, Depends(HTTPBasic())]

# Bu funksiya autentifikatsiya jarayonining "yuragi" hisoblanadi.
def get_current_user(session: db_dep, credential: basic_auth_dep):
    stmt = select(User).where(User.email == credential.username).options(
        joinedload(User.profession)
    )
        
    user = session.execute(stmt).scalars().first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(credential.password, user.password_hash):
        raise HTTPException(
            status_code=401, detail="Qayta tasdiqlanuvchi parol to'g'ri kelmadi!!"
        )

    return user


current_user_basic_dep = Annotated[User, Depends(get_current_user)]


def get_session_from_cookie(session:Annotated[str | None, Cookie()] = None):
    if not session:
        raise HTTPException(status_code=401, detail="Session token topilmadi")

    return session

session_dep = Annotated[str, Depends(get_session_from_cookie)]

def get_current_user_session(session: db_dep, sessionId:session_dep):
    stmt = select(UserSessionToken).where(UserSessionToken.token == sessionId)
    session_odj = (session.execute(stmt).scalars().first())
 

    if not session_odj:
        raise HTTPException(status_code=401, detail="Noto'g'ri session token")

    if session_odj and session_odj.expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Session token muddati tugagan")

    return session_odj.user
