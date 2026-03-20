from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.module.categories.models import Category
from app.module.categories.schemas import CategoryBase


# Получить категорию по ID
async def get_category(db: AsyncSession, category_id: int) -> Category | None:
    result = await db.scalar(select(Category).where(Category.id == category_id))
    return result


# Получить категорию по имени
async def get_category_by_name(db: AsyncSession, name: str) -> Category | None:
    result = await db.scalar(select(Category).where(Category.name == name))
    return result


# Получить список всех категорию
async def get_categories(db: AsyncSession, skip: int, limit: int) -> Sequence[Category]:
    result = await db.scalars(select(Category).offset(skip).limit(limit))
    return result.all()


# Создать новую категорию
async def create_category(db: AsyncSession, category: CategoryBase) -> Category:
    db_category = Category(name=category.name)
    db.add(db_category)
    await db.commit()
    await db.refresh(db_category)
    return db_category
