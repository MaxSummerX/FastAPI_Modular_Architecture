from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.module.posts.models import Post
from app.module.posts.schemas import PostBase


# Получить пост по ID
async def get_post(db: AsyncSession, post_id: int) -> Post | None:
    result = await db.scalar(select(Post).where(Post.id == post_id))
    return result


# Получить список всех постов или по ID категориии
async def get_posts(
    db: AsyncSession, category_id: int | None = None, skip: int = 0, limit: int = 100
) -> Sequence[Post]:
    query = select(Post)
    if category_id is not None:
        query = query.where(Post.category_id == category_id)
    result = await db.scalars(query.offset(skip).limit(limit))
    return result.all()


# Создать новый пост
async def create_post(db: AsyncSession, post: PostBase) -> Post:
    db_post = Post(title=post.title, content=post.content, category_id=post.category_id)
    db.add(db_post)
    await db.commit()
    await db.refresh(db_post)
    return db_post
