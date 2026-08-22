from fastapi import APIRouter

from app.config.database import AsSessionLocal
from app.schemas.UserSchemas import UserCreate
from app.services.User import create_user, get_readers

router_user = APIRouter(prefix="/users", tags=["Users"])  # Создаём роутер


@router_user.get("/")
async def get_users_list():
    """Эндпоинт просмотра списка юзеров"""
    async with AsSessionLocal() as db:
        view_users = await get_readers(db)
        result = []
        for user in view_users:
            result.append(
                {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email
                }
            )
        return result

@router_user.post("/")
async def new_user(cr_user: UserCreate):
    """Эндпоинт создания юзера"""
    async with AsSessionLocal() as db:
        db_user = await create_user(db, cr_user)
        return {
            "id": db_user.id,
            "username": db_user.username,
            "email": db_user.email,
            "message": f"Зарегистрирован новый пользователь: {cr_user.username}, {cr_user.email}"
        }  # Возвращаем занесение в БД нового юзера


@router_user.get("/{user_id}/")
async def find_user(user_id: int):
    """Эндпоинт просмота юзера"""
    pass
