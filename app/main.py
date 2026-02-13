from fastapi import FastAPI
from app.router import (
    post_router,
    category_router,
    user_router,
    comment_router,
    weather_router,
    auth_router,
    tag_router,
)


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
