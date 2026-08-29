from xmlrpc.client import DateTime

from pydantic import BaseModel


class PhotoCreate(BaseModel):
    id: int
    title: str
    description: str | None = None
    date_created: DateTime
    date_updated: DateTime


class PhotoUpdate(BaseModel):
    title: str
    description: str | None = None


class FindPhoto(BaseModel):
    title: str
