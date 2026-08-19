from fastapi import FastAPI

from routers.Organization import router_org
from routers.User import router_user

app = FastAPI()

# Подключаем роутеры
app.include_router(router_user)
app.include_router(router_org)
