from pydantic import BaseModel,EmailStr,Field
from uuid import UUID


class UserBase(BaseModel):
    name: str
    email: str


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=64,
        description="Password must be 8 to 64 characters"
    )
    name: str

class UserUpdate(UserBase):
    pass


class UserLogin(BaseModel):
    email: EmailStr
    password: str 

class TokenResponse(BaseModel):
    access_token: str
    token_type: str


class UserResponse(UserBase):
    id: UUID

    class Config:
        from_attributes = True
