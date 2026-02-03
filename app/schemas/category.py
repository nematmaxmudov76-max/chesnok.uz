from datetime import datetime

from pydantic import BaseModel


class CategoryCreateRequest(BaseModel):
    name: str
    slug: str


class CategoryListResponse(BaseModel):
    id: int
    name: int
    slug: int
    created_at: datetime

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 6,
                    "name": "Jahon yangiliklari",
                    "slug": "Rossiyaga-qarshi-davo-kiritgan-Qirg'iziston",
                    "is_active": True,
                    "created_at": "2026-19-01T13:01:18.001Z",
                }
            ]
        }
    }


class CategoryUpdateRequest(BaseModel):
    name: str | None = None
    is_active: bool | None = None
