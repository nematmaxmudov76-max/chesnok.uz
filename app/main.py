from fastapi import FastAPI
from app.router import post_router, category_router, user_router

app = FastAPI(
    title="Chesnokdek achchiq yangiliklar",
    description="Chesnokuz - news website inspired from Qalampir.uz, built in FastAPI",
)

app.include_router(post_router)
app.include_router(category_router)
app.include_router(user_router)







