from typing import Optional
from pydantic import BaseModel, EmailStr, validator

MAX_PASSWORD_BYTES = 72

class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str

    @validator("password")
    def validate_password_length(cls, v):
        encoded = v.encode("utf-8")
        if len(encoded) > MAX_PASSWORD_BYTES:
            # truncate safely
            return encoded[:MAX_PASSWORD_BYTES].decode("utf-8", errors="ignore")
        return v


class UserUpdate(UserBase):
    password: Optional[str] = None


class UserRead(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True
