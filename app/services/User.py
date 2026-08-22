from passlib.context import CryptContext
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.User import User
from app.schemas.UserSchemas import UserCreate

pwd_context = CryptContext(
    schemes=["argon2"],
    deprecated="auto",
    bcrypt__truncate_error=False
)

async def create_user(db: AsyncSession, user_create: UserCreate):
    """Создание нового пользователя"""
    hashed_password = pwd_context.hash(user_create.password)
    db_user = User(
        email=user_create.email,
        hashed_password=hashed_password,
        username=user_create.username,
        fullname=user_create.fullname
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def get_readers(db):
    """Просмотр списка пользователей"""
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users