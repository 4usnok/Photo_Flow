from fastapi import APIRouter, HTTPException
from starlette import status

from app.config.database import AsSessionLocal
from app.schemas.UserSchemas import UserCreate
from app.services.User import create_user, get_users, find_user_by_username, del_user

router_user = APIRouter(prefix="/users", tags=["Users"])  # настройка роутера


@router_user.post("/signup", summary="Create new user", tags=["Users"])
async def new_user(data: UserCreate):
    """Эндпоинт для регистрации и создания нового пользователя"""
    async with AsSessionLocal() as db:
        db_user = await create_user(db, data)
        if db_user is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists"
            )
        return {
            "email": db_user.email,
            "username": db_user.username,
            "fullname": db_user.fullname,
            "message": f"Зарегистрирован новый пользователь: {data.username}, {data.email}",
        }  # Возвращаем занесение в БД нового юзера


@router_user.get("/")
async def get_users_list():
    """Эндпоинт просмотра списка юзеров"""
    async with AsSessionLocal() as db:
        view_users = await get_users(db)
        result = []
        if result is not None:
            for user in view_users:
                result.append(
                    {
                        "id": user.id,
                        "username": user.username,
                        "email": user.email,
                        "fullname": user.fullname,
                    }
                )
            return result


@router_user.get("/{user_name}/")
async def find_user(view_user: str):
    """Эндпоинт поиска юзера по его никнейму"""
    async with AsSessionLocal() as db:
        view_user = await find_user_by_username(db, view_user)
        if not view_user:
            return {"error": "User not found"}
        return {
            "id": view_user.id,
            "username": view_user.username,
            "email": view_user.email,
            "fullname": view_user.fullname,
        }


@router_user.delete("/{user_id}/")
async def delete_user(user_id: int):
    """Эндпоинт удаления юзера по его id"""
    async with AsSessionLocal() as db:
        success = await del_user(db, user_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return {"message": f"User with ID {user_id} deleted successfully"}
