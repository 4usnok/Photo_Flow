from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import auth
from app.config.database import engine, Base
from app.routers.User import router_user


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

# Подключаем роутеры
app.include_router(router_user)
app.include_router(auth.router)

# app.include_router(router_photo)
# app.include_router(router_album)
# app.include_router(router_favorite)
# app.include_router(router_photo_version)
# app.include_router(router_deleted_photo)
# app.include_router(router_deleted_album)
