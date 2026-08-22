from fastapi import APIRouter

from app.schemas.OrganizationSchemas import Organization

router_org = APIRouter(prefix="/org", tags=["Organization"])  # Создаём роутер


@router_org.get("/")
async def get_org_list(org_list: Organization):
    """Эндпоинт просмотра списка организаций"""
    return {
        "message": f"Список организаций: {org_list}"
    }  # Возвращаем список юзеров из бд


@router_org.post("/")
async def create_org(create_org: Organization):
    """Эндпоинт создания организации"""
    return {
        "message": f"Зарегистрирована новая организация: {create_org}"
    }  # Возвращаем занесение в БД
    # новой организации


@router_org.get("/{org_id}/")
async def create_org(org_id: int):
    """Эндпоинт просмотра организации"""
    return {
        "message": f"Вы выбрали {org_id} организацию"
    }  # Возвращаем занесение в БД новой организации
