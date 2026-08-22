from sqlalchemy import Column, Integer, String

from ..config.database import Base


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    fullname = Column(String, index=True)
    email = Column(String, unique=True, index=True)
