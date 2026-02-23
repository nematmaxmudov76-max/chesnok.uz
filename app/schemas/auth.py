from pydantic import BaseModel, EmailStr, model_validator
from zxcvbn import zxcvbn
from datetime import datetime


class UserRegisterRequest(BaseModel):
    email: EmailStr
    password: str
    password2: str

    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.password2:
            raise ValueError("password2 noto'g'ri kiritildi")

        if len(self.password) < 8:
            raise ValueError("password 8 ta belgidan kam bo'lmasligi kerak")

        if zxcvbn(self.password) and zxcvbn(self.password)["score"] < 3:
            raise ValueError("Password is mukammal emas!")

        return self


class UserRegisterResponse(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime


class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str


## SESSION TOKEN SCHEMAS


class SessionTokenResponse(BaseModel):
    token: str
    expires_at: datetime


class RefreshTokenRequest(BaseModel):
    refresh_token: str
