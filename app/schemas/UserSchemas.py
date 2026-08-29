from typing import Optional

from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
    fullname: Optional[str] = None


class UserCreateAnswer(BaseModel):
    email: EmailStr
    username: str
    fullname: Optional[str] = None
    active: Optional[bool] = None


class UserUpdate(BaseModel):
    email: EmailStr
    password: str
    username: str
    fullname: Optional[str] = None


class FindUser(BaseModel):
    username: str
