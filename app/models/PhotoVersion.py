from sqlalchemy import Column, Integer

from app.config.database import Base


class PhotoVersion(Base):
    """Модель для разных версий фото"""

    __tablename__ = "photoversion"

    id = Column(Integer, primary_key=True, index=True)
