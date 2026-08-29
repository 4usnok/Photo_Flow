from sqlalchemy import Integer, Column

from app.config.database import Base


class DeletedAlbum(Base):
    """Модель для удалённых альбомов"""

    __tablename__ = "deletedPhoto"

    id = Column(Integer, primary_key=True, index=True)
