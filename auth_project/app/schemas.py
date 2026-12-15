from enum import Enum
from pydantic import BaseModel, Field


class Role(str, Enum):
    user = "user"
    admin = "admin"


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_]+$")
    # bcrypt only uses the first 72 bytes, so cap the length
    password: str = Field(min_length=8, max_length=72)


class UserPublic(BaseModel):
    username: str
    role: Role


class Token(BaseModel):
    access_token: str
    token_type: str


class RoleUpdate(BaseModel):
    role: Role