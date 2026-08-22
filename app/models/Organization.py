from sqlalchemy import Column, Integer, String, INTEGER

from core.database import Base


class Organization(Base):
    __tablename__ = "organization"

    id = Column(Integer, primary_key=True, index=True)
    org_title = Column(String)
    email = Column(String, index=True, unique=True)
    description = Column(String, index=True)
    number = Column(Integer, index=True, unique=True)
