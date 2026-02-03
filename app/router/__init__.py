from .posts import router as post_router
from .category import router as category_router
from .user import router as user_router
from .comment import router as comment_router
from .weather import router as weather_router
from .uesr2 import router as user2_router 

__all__ = ["post_router", "category_router", "user_router", "comment_router", "weather_router", "user2_router"]


