from sqlalchemy import Column, Integer, String, Boolean, DateTime, func

from ..config.database import Base


class User(Base):
    """Модель для пользователей"""

    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

    # Доп. поля
    fullname = Column(String, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_fullname = Column(String, nullable=True)
    last_login = Column(DateTime(timezone=True), nullable=True)
