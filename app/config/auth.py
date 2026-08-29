import os
from datetime import timedelta, datetime, timezone

from dotenv import load_dotenv
from fastapi import APIRouter
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from passlib.context import CryptContext

router = APIRouter(prefix="/auth")

load_dotenv()
JWT_SECRET_KEY = os.getenv("SECRET_KEY")
JWT_REFRESH_SECRET_KEY = os.getenv("JWT_REFRESH_SECRET_KEY")

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_DAYS = 7

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")


def get_hashed_password(password: str) -> str:
    """Хэширование пароля для сохранения в базу"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверка пароля с хешем в базе"""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """Создание JWT токена"""
    to_encode = data.copy()  # Копируем данные
    if expires_delta:  # Проверяем время жизни
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode.update({"exp": expire})  # Добавляем время жизни токена
    encoded_jwt = jwt.encode(
        to_encode, JWT_SECRET_KEY, algorithm=ALGORITHM
    )  # Кодируем токен
    return encoded_jwt  # Возвращаем токен


def create_refresh_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """Создание JWT REFRESH токена"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})  # Добавляем время жизни токена
    encoded_jwt = jwt.encode(to_encode, JWT_REFRESH_SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def verify_token(token: str, token_type: str = "access") -> dict | None:
    """Валидация токена"""
    try:
        if token_type == "access":
            secret_key = JWT_SECRET_KEY
        else:
            secret_key = JWT_REFRESH_SECRET_KEY
        payload = jwt.decode(token, secret_key, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
