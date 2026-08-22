from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config.database import engine, Base
from app.routers.Organization import router_org
from app.routers.User import router_user


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

# Подключаем роутеры
app.include_router(router_user)
app.include_router(router_org)
