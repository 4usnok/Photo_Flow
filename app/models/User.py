from pydantic import BaseModel

class User(BaseModel):
    id: int
    description: str
    price: float