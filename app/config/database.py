import os

from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base

load_dotenv()
USER_NAME_DB = os.getenv('USER_NAME_DB')
PASSWORD_DB = os.getenv('PASSWORD_DB')
DB_NAME = os.getenv('DB_NAME')


DATABASE_URL=f"postgresql+asyncpg://{USER_NAME_DB}:{PASSWORD_DB}@localhost:5432/{DB_NAME}"

engine = create_async_engine(DATABASE_URL) # Асинхронный ORM движок
AsSessionLocal = async_sessionmaker(
    engine
)
Base = declarative_base()
