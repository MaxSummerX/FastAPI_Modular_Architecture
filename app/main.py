import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.database import create_db_and_tables
from app.module.categories import routers as categories_routers
from app.module.posts import routers as posts_routers


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("       -> Приложение запускается. Создаем базу данных...")
    await create_db_and_tables()
    logger.info("       -> База данных инициализирована.")
    yield
    logger.info("       -> Приложение завершает работу.")


app = FastAPI(title="Просто Блог на FastAPI и SQLAlchemy", lifespan=lifespan)


app.include_router(categories_routers.router)
app.include_router(posts_routers.router)


@app.get("/")
async def root() -> dict[str, str]:
    """Корневой эндпойнт"""
    return {"message": "Это Модульный проект из курса 'Продвинутый FastAPI для продолжающих'"}
