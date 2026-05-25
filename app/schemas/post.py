from datetime import datetime

from pydantic import BaseModel


class PostCreateRequest(BaseModel):
    title: str
    body: str
    users_id: int


class PostListResponse(BaseModel):
    id: int
    title: str
    slug: str
    body: str
    is_active: bool
    created_at: datetime

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 6,
                    "title": "Pingvin temada, but why?, but how?",
                    "slug": "pingvin-temada-but-why-but-how",
                    "body": "Pingvin ichtimoiy tarmoqda mashxur bo'ldi",
                    "is_active": True,
                    "created_at": "2026-19-01T13:01:18.001Z",
                }
            ]
        }
    }


class PostUpdateRequest(BaseModel):
    title: str | None = None
    body: str | None = None
    is_active: bool | None = None
