from datetime import datetime

from pydantic import BaseModel


class AlbumCreate(BaseModel):
    id: int
    title: str
    description: str | None = None
    date_created: datetime
    date_updated: datetime


class AlbumUpdate(BaseModel):
    title: str
    description: str | None = None


class FindAlbum(BaseModel):
    title: str
