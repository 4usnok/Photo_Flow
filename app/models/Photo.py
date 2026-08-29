from sqlalchemy import Column, Integer, String, DateTime

from app.config.database import Base


class Photo(Base):
    """Модель для фотографий"""

    __tablename__ = "photo"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    date_created = Column(DateTime, index=True)
    date_updated = Column(DateTime, index=True)
