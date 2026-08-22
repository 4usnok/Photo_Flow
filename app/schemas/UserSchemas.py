from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    username: str
    fullname: str | None = None


class FindUserByUsername(BaseModel):
    fullname: str | None = None
