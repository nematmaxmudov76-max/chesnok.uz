# CommentCreateRequest, CommentListPesponse, CommentUpdateRequest
from datetime import datetime

from pydantic import BaseModel


class CommentCreateRequest(BaseModel):
    users_id: int
    text: str


class CommentListResponse(BaseModel):
    id: int
    users_id: int
    text: str
    is_active: bool
    created_at: datetime


class CommentUpdateRequest(BaseModel):
    id: int
    text: str | None = None
    is_active: bool | None = None
