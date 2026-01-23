from datetime import datetime

from pydantic import BaseModel

class PostCreateRequest(BaseModel):
    title:str
    body:str

class PostListResponse(BaseModel):
    id:int
    title:str
    slug:str
    body:str
    is_active:bool
    created_at:datetime

