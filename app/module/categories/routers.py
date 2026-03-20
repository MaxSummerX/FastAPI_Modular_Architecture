from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_async_db
from app.module.categories import crud
from app.module.categories.schemas import Categories, Category, CategoryBase


router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("/")
async def read_categories(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_async_db)) -> Categories:
    """Получить список всех категорий."""
    result = await crud.get_categories(db, skip=skip, limit=limit)
    return Categories(categories=[Category.model_validate(category) for category in result])


@router.post("/", status_code=201)
async def create_category(category: CategoryBase, db: AsyncSession = Depends(get_async_db)) -> Category:
    """Создать новую категорию ."""
    db_category = await crud.get_category_by_name(db, name=category.name)
    if db_category:
        raise HTTPException(status_code=400, detail="Category with this name already exists")
    result = await crud.create_category(db, category=category)
    return Category.model_validate(result)


@router.get("/{category_id}")
async def read_category(category_id: int, db: AsyncSession = Depends(get_async_db)) -> Category:
    """Получить категорию по ID"""
    db_category = await crud.get_category(db, category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return Category.model_validate(db_category)
