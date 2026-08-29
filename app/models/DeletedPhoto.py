from sqlalchemy import Column, Integer

from app.config.database import Base


class DeletedPhoto(Base):
    """Модель для удалённых фото"""

    __tablename__ = "deletedPhoto"

    id = Column(Integer, primary_key=True, index=True)
