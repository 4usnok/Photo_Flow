from pydantic import BaseModel


class Organization(BaseModel):
    org_title: str
    email: str
    description: str | None = None
    number: int | None = None
