from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_async_db
from app.module.categories import crud as categories_crud
from app.module.posts import crud
from app.module.posts.schemas import Post, PostBase, Posts


router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("/")
async def read_posts(
    category_id: int | None = None, skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_async_db)
) -> Posts:
    """Получить спискок всех постов или постов по ID категории."""
    if category_id is not None:
        # Проверяем что категория существует (иначе вернём 404, вместо пустого списка)
        category = await categories_crud.get_category(db, category_id=category_id)
        if category is None:
            raise HTTPException(status_code=404, detail="Category not found")
    posts = await crud.get_posts(db, category_id=category_id, skip=skip, limit=limit)
    return Posts(posts=[Post.model_validate(post) for post in posts])


@router.post("/", status_code=201)
async def create_post(post: PostBase, db: AsyncSession = Depends(get_async_db)) -> Post:
    """Создать новый пост."""
    # Проверяем существует ли категория, используя CRUD из другого модуля
    category = await categories_crud.get_category(db, category_id=post.category_id)
    if category is None:
        raise HTTPException(status_code=400, detail="Invalid category_id")
    # Создаём пост через CRUD своего модуля
    db_post = await crud.create_post(db, post=post)
    return Post.model_validate(db_post)


@router.get("/{post_id}")
async def read_post(post_id: int, db: AsyncSession = Depends(get_async_db)) -> Post:
    """Получить пост по ID"""
    db_post = await crud.get_post(db, post_id=post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return Post.model_validate(db_post)
