import httpx
from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.models import Comment
from app.database import db_dep
from app.utils import generate_slug
from app.schemas.comment import (
    CommentCreateRequest,
    CommentListResponse,
    CommentUpdateRequest,
)


router = APIRouter(prefix="/comment", tags=["Comments"])


@router.get("/", response_model=list[CommentListResponse])
async def get_comment(session: db_dep, users_id: int | None = None):
    stmt = select(Comment)

    if users_id is not None:
        stmt = stmt.where(Comment.users_id == users_id)

    stmt = stmt.order_by(Comment.created_at.desc())
    res = session.execute(stmt)
    return res.scalars().all()


@router.get("/{is_active}/", response_model=CommentListResponse)
async def get_active(session: db_dep, is_active: bool | None = None):
    stmt = select(Comment).where(Comment.is_active == is_active)
    res = session.execute(stmt)
    hold = res.scalars().first()

    return hold


@router.post("/create/")
async def create_comment(session: db_dep, create_data: CommentCreateRequest):
    comment = Comment(
        users_id=create_data.users_id,
        text=create_data.text,
    )

    session.add(comment)
    session.commit()
    session.refresh(comment)
    return comment


@router.put("/")
async def comment_update(
    session: db_dep, coomment_id: int, update_data: CommentUpdateRequest
):
    stmt = select(Comment).where(Comment.id == coomment_id)
    res = session.execute(stmt)
    hold = res.scalars().first()
    if not hold:
        raise HTTPException(status_code=404, detail="Comment not found")
    if update_data.text is not None:
        hold.text = update_data.text
    if update_data.is_active is not None:
        hold.is_active = update_data.is_active
    session.add(hold)
    session.commit()
    session.refresh(hold)

    return hold


@router.patch("/")
async def comment_update(
    session: db_dep, coomment_id: int, update_data: CommentUpdateRequest
):
    stmt = select(Comment).where(Comment.id == coomment_id)
    res = session.execute(stmt)
    hold = res.scalars().first()
    if not hold:
        raise HTTPException(status_code=404, detail="Comment not found")

    session.add(hold)
    session.commit()
    session.refresh(hold)

    return hold


@router.delete("/", status_code=204)
async def delete_comment(session: db_dep, comment_id: int):
    stmt = select(Comment).where(Comment.id == comment_id)
    res = session.execute(stmt)
    hold = res.scalars().first()

    if not hold:
        raise HTTPException(status_code=404, detail="Comment not found")

    session.delete(hold)
    session.commit()
