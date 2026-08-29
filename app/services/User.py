from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.User import User
from app.config.auth import pwd_context
from app.schemas.UserSchemas import UserCreate


async def create_user(db: AsyncSession, user_create: UserCreate):
    """Создание нового пользователя"""
    hashed_password = pwd_context.hash(user_create.password)
    # Проверка на уникальность по mail
    res_mail = await db.execute(select(User).where(User.email == user_create.email))
    existing_mail = res_mail.scalar_one_or_none()
    if existing_mail:
        raise HTTPException(status_code=400, detail="Email already exists")
    # Проверка на уникальность по username
    res_username = await db.execute(
        select(User).where(User.username == user_create.username)
    )
    existing_username = res_username.scalar_one_or_none()
    if existing_username:
        raise HTTPException(status_code=400, detail="Username already exists")
    db_user = User(
        email=user_create.email,
        hashed_password=hashed_password,
        username=user_create.username,
        fullname=user_create.fullname,
    )
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user


async def get_users(db):
    """Просмотр списка пользователей"""
    result = await db.execute(select(User))
    users = result.scalars().all()
    return users


async def find_user_by_username(db, username: str):
    """Просмотр списка пользователей по их уникальному юзернейму"""
    result = await db.execute(select(User).where(User.username == username))
    users = result.scalars().first()
    return users


async def get_user_by_id(db, user_id: int):
    """Поиск по пользователя по id"""
    result = await db.execute(select(User).where(User.id == user_id))
    users = result.scalars().first()
    return users


async def del_user(db, user_id: int):
    """Удаление пользователя по id"""
    user = await get_user_by_id(db, user_id)
    if not user:
        return False
    await db.delete(user)
    await db.commit()
    return True
