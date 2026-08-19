from pydantic import BaseModel


class Organization(BaseModel):
    id: int
    org_name: str
    description: str
    email: str
