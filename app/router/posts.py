import httpx
from fastapi import APIRouter, HTTPException, Request
from sqlalchemy import select
from datetime import timedelta, datetime

from app.limiter import limiter
from app.models import Post, User, post_tag_m2m_table
from app.database import db_dep
from app.schemas.post import PostListResponse, PostCreateRequest, PostUpdateRequest
from app.utils import generate_slug


router = APIRouter(prefix="/posts", tags=["Posts"])


@router.get("/", response_model=list[PostListResponse])
@limiter.limit("10/minute")
async def get_posts(
    request: Request,
    session: db_dep, 
    is_active: bool = None,
    category_id: int = None,
    tag_id: int = None,
    ):
    stmt = (
        select(Post)
        .join(post_tag_m2m_table, Post.id == post_tag_m2m_table.c.post_id)
        )

    if is_active is not None:
        stmt = stmt.where(Post.is_active == is_active)

    if category_id is not None:
        stmt = stmt.where(Post.category_id == category_id)

    if tag_id is not None:
        stmt = stmt.where(post_tag_m2m_table.c.tag_id == tag_id)

    stmt = stmt.order_by(Post.created_at.desc())
    res = session.execute(stmt)
    return res.scalars().all()


@router.get("/{slug}/", response_model=PostListResponse)
async def get_post(session: db_dep, slug: str):
    stmt = select(Post).where(Post.slug.like(f"%{slug}%"))
    res = session.execute(stmt)
    post = res.scalars().first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return post


# GET TREND POSTS
@router.get("/trends/", response_model=list[PostListResponse])
async def get_trends(session: db_dep):
    stmt = (
        select(Post)
        .where(Post.created_at <= datetime.now() - timedelta(days=7))
        .order_by(Post.likes_count.desc())
        .limit(5)
    )
    res = session.execute(stmt)
    hold = res.scalars().all()

    if not hold:
        raise HTTPException(status_code=404, detail="post not found")

    return hold


@router.post("/create/")
async def post_create(
    session: db_dep, create_data: PostCreateRequest
):  # Check if user exists
    user_stmt = select(User).where(User.id == create_data.users_id)
    user_result = session.execute(user_stmt)
    user = user_result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=404, detail=f"User with id {create_data.users_id} not found"
        )

    post = Post(
        title=create_data.title,
        body=create_data.body,
        slug=generate_slug(create_data.title),
        users_id=create_data.users_id,
    )

    session.add(post)
    session.commit()
    session.refresh(post)

    return post


@router.put("/")
async def post_update(session: db_dep, post_id: int, update_data: PostUpdateRequest):
    stmt = select(Post).where(Post.id == post_id)
    res = session.execute(stmt)
    post = res.scalars().first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if update_data.title:
        post.title = update_data.title
        post.slug = generate_slug(update_data.title)

    if update_data.body:
        post.body = update_data.body

    if update_data.is_active:
        post.is_active = update_data.is_active

    session.commit()
    session.refresh(post)

    return post


@router.patch("/")
async def post_update_patch(
    session: db_dep, post_id: int, update_data: PostUpdateRequest
):
    stmt = select(Post).where(Post.id == post_id)
    res = session.execute(stmt)
    post = res.scalars().first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if update_data.title:
        post.title = update_data.title
        post.slug = generate_slug(update_data.title)

    if update_data.body:
        post.body = update_data.body

    if update_data.is_active:
        post.is_active = update_data.is_active

    session.commit()
    session.refresh(post)

    return post


@router.delete("/", status_code=204)
async def post_delete(session: db_dep, post_id: int):
    stmt = select(Post).where(Post.id == post_id)
    res = session.execute(stmt)
    post = res.scalars().first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    session.delete(post)
    session.commit()
