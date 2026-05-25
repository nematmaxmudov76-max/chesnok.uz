from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware   
from starlette.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.limiter import limiter
from app.middleware import TimeCounterMiddleware

from app.router import (
    post_router,
    category_router,
    user_router,
    comment_router,
    weather_router,
    auth_router,
    tag_router,
    file_form_router,
)
from app.admin.setting import admin
from app.exception import ToxirPcBroken, toxir_pc_broken_exc, zero_division_error_exc


app = FastAPI(
    title="Chesnok",
    description="Chesnok xabarlari",
)

app.include_router(auth_router)
app.include_router(post_router)
app.include_router(category_router)
app.include_router(user_router)
app.include_router(comment_router)
app.include_router(weather_router)
app.include_router(tag_router)
app.include_router(file_form_router)


app.add_exception_handler(ZeroDivisionError, zero_division_error_exc)
app.add_exception_handler(ToxirPcBroken, toxir_pc_broken_exc)
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

admin.mount_to(app=app)

app.add_middleware(TrustedHostMiddleware, allowed_hosts=["*"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.add_middleware(TimeCounterMiddleware)

app.state.limiter = limiter

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static",
)
