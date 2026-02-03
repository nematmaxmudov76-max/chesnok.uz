from pydantic import BaseModel


class UserCreateRequest(BaseModel):
    email: str
    password_hash: str
    first_name: str
    last_name: str
    bio: str


class UserListResponse(BaseModel):
    id: int
    emil: str
    password_hash: str
    first_name: str
    last_name: str
    bio: str
    is_active: bool
    is_superuser: bool
    is_staff: bool

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": 6,
                    "email": "eshmat@gmail.com",
                    "password_hash": "eshmat123",
                    "first_name": "Eshmat",
                    "last_name": "Eshmatov",
                    "bio": "Eshmat yaxshi o'quvchi, lekin u dangasa bilmaydi",
                    "is_active": True,
                    "is_superuser": False,
                    "is_staff": False,
                    "created_at": "2026-19-01T13:01:18.001Z",
                }
            ]
        }
    }


class UserUpdateRequest(BaseModel):
    email: str | None = None
    password_hash: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    is_active: bool | None = None
    is_superuser: bool | None = None
    is_staff: bool | None = None
