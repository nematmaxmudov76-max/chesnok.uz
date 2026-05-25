from typing import Annotated
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, Cookie, Request
from fastapi.security import (
    HTTPBasicCredentials,
    HTTPBasic,
    HTTPBearer,
    HTTPAuthorizationCredentials,
)
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from app.models import User, UserSessionToken
from app.database import db_dep
from app.utils import verify_password, decode_jwt_token
from app.config import settings


basic_auth_dep = Annotated[HTTPBasicCredentials, Depends(HTTPBasic())]

jwt_security = HTTPBearer(auto_error=False)


# Bu funksiya autentifikatsiya jarayonining "yuragi" hisoblanadi.
def get_current_user(session: db_dep, credential: basic_auth_dep):
    stmt = (
        select(User)
        .where(User.email == credential.username)
        .options(joinedload(User.profession))
    )

    users = session.execute(stmt).scalars().first()

    if not users:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(credential.password, users.password_hash):
        raise HTTPException(
            status_code=401, detail="Qayta tasdiqlanuvchi parol to'g'ri kelmadi!!"
        )

    return users


current_user_basic_dep = Annotated[User, Depends(get_current_user)]


def get_session_from_cookie(session: Annotated[str | None, Cookie()] = None):
    if not session:
        raise HTTPException(status_code=401, detail="Session token topilmadi")

    return session


session_cookie_dep = Annotated[str, Depends(get_session_from_cookie)]


def get_current_user_session(session: db_dep, request: Request):
    sessionID = request.cookies.get("session_id")

    if not sessionID:  # request ketishdan oldin session_id kalitni qidirish
        raise HTTPException(status_code=401, detail="Not authenticated")

    # modelsdagi UserSessionToken tabledagi token bilan teshkirish
    stmt = select(UserSessionToken).where(UserSessionToken.token == sessionID)
    sessionOBJ = (session.execute(stmt)).scalars().first()

    if not sessionOBJ:
        raise HTTPException(status_code=401, detail="Not authenticade")

    if sessionOBJ.expires_at < datetime.now(tz=timedelta.utc):
        session.delete(sessionOBJ)
        session.commit()
        raise HTTPException(status_code=401, detail="Not authtenticated")

    stmt = (
        select(User)
        .where(User.id == sessionOBJ.users_id)
        .options(joinedload(User.profession))
    )
    users = session.execute(stmt).scalars().first()

    if not users or users.is_deleted:
        raise HTTPException(status_code=404, detail="User not found")

    return users


session_auth_dep = Annotated[User, Depends(get_current_user_session)]


def get_current_user_jwt(
    session: db_dep, credentials: HTTPAuthorizationCredentials = Depends(jwt_security)
):
    if not credentials:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    print(credentials.credentials)

    decoded = decode_jwt_token(credentials.credentials)
    users_id = decoded["sub"]
    exp = datetime.fromtimestamp(decoded["exp"], tz=timezone.utc)

    if exp < datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Token expired.")

    stmt = select(User).where(User.id == users_id).options(joinedload(User.profession))
    users = session.execute(stmt).scalars().first()

    if not users or users.is_deleted:
        raise HTTPException(status_code=404, detail="User not found")

    return users


current_user_jwt_dep = Annotated[User, Depends(get_current_user_jwt)]
