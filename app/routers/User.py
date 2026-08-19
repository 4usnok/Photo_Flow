from fastapi import APIRouter

from models.User import User

router_user = APIRouter(prefix="/users", tags=["Users"])  # Создаём роутер


@router_user.get("/")
async def get_users_list(item_list: User):
    """Эндпоинт просмотра списка юзеров"""
    return {
        "message": f"Список пользователей: {item_list}"
    }  # Возвращаем список юзеров из бд


@router_user.post("/")
async def new_user(item: User):
    """Эндпоинт создания юзера"""
    return {
        "message": f"Зарегистрирован новый пользователь: {item}"
    }  # Возвращаем занесение в БД нового юзера


@router_user.get("/{user_id}/")
async def find_user(user_id: int):
    """Эндпоинт просмота юзера"""
    return {
        "message": f"Вы выбрали {user_id} пользователя"
    }  # Возвращаем занесение в БД нового юзера
