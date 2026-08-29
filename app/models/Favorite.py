from sqlalchemy import Integer, Column

from app.config.database import Base


class Favorite(Base):
    """Модель для избранных фото"""

    __tablename__ = "favorite"

    id = Column(Integer, primary_key=True, index=True)
