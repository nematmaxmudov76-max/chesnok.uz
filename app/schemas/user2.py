from pydantic import BaseModel, EmailStr
from pydantic import BaseModel, EmailStr    
class UserCreateRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    first_name: str | None = None
    last_name: str | None = None