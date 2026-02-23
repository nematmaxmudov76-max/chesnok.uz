from .posts import router as post_router
from .category import router as category_router
from .user import router as user_router
from .comment import router as comment_router
from .weather import router as weather_router
from .auth import auth_router
from .tag import router as tag_router
from .file_form import router as file_form_router
# from .authentication import router as auth_router


__all__ = [
    "post_router",
    "category_router",
    "user_router",
    "comment_router",
    "weather_router",
    "auth_router",
    "tag_router",
    "file_form_router",
]
