from fastapi import APIRouter, HTTPException, Path, Query, Body, Cookie
from sqlalchemy import select
from app.models import Category
from app.database import db_dep
from app.schemas.category import (
    CategoryCreateRequest,
    CategoryListResponse,
    CategoryUpdateRequest,
)
from app.utils import generate_slug
from pydantic import BaseModel, Field

router = APIRouter(prefix="/category", tags=["Categories"])


class CategoryRequest(BaseModel):
    id: int = Field(gt=0, lt=100)
    name: str
    is_active: bool


class InfoOunerRequest(BaseModel):
    id: int = Field(gt=0, lt=100)
    first_name: str
    last_name: str
    is_active: bool | None = None
    is_staff: bool


@router.get("/", response_model=list[CategoryListResponse])
async def get_categories(session: db_dep, is_active: bool | None = None):
    stmt = select(Category)

    if is_active is not None:
        stmt = stmt.where(Category.is_active == is_active)

    stmt = stmt.order_by(Category.created_at.desc())
    res = session.execute(stmt)
    return res.scalars().all()


@router.get("/{slug}/", response_model=list[CategoryListResponse])
async def get_sulg(session: db_dep, slug: str):
    stmt = select(Category).where(Category.slug.ilike(f"%{slug}%"))
    res = session.execute(stmt)
    path = res.scalars().first()

    if not path:
        raise HTTPException(status_code=404, detail="Slug not found")

    return path


@router.post("/create/")
async def category_create(session: db_dep, creat_data: CategoryCreateRequest):
    category = Category(name=creat_data.name, slug=generate_slug(creat_data.slug))
    session.add(category)
    session.commit()
    session.refresh(category)

    return category


# path parametr + filtr
@router.get("/search1/{category_id}/")
async def category_search(category_id: int = Path(gt=0, lt=100)):
    return {"category_id": category_id}


@router.post("/create/")
async def new_item(
    category: CategoryRequest,
    info_ouner: InfoOunerRequest,
    info_id: int = Path(gt=0, lt=100),
):
    return {"info_id:": info_id, "category:": category, "info_ouner:": info_ouner}


@router.put("/")
async def category_put(
    session: db_dep, category_id: int, update_date: CategoryUpdateRequest
):
    stmt = select(Category).where(Category.id == category_id)
    res = session.execute(stmt)
    hold = res.scalars().first()

    if not hold:
        raise HTTPException(status_code=404, detail="Category not found")
    hold.name = update_date.name
    hold.slug = generate_slug(update_date.slug)
    session.commit()
    session.refresh(hold)

    return hold


@router.patch("/")
async def category_patch(
    session: db_dep, category_id: int, update_date: CategoryUpdateRequest
):
    stmt = select(Category).where(Category.id == category_id)
    res = session.execute(stmt)
    hold = res.scalars().first()

    if not hold:
        raise HTTPException(status_code=404, detail="Category not found")

    hold.name = update_date.name
    hold.slug = generate_slug(update_date.slug)
    session.commit()
    session.refresh(hold)

    return hold


@router.delete("/", status_code=204)
async def category_delete(session: db_dep, category_id: int):
    stmt = select(Category).where(Category.id == category_id)
    res = session.execute(stmt)
    hold = res.scalars().first()

    if not hold:
        raise HTTPException(status_code=404, detail="Category_id not found")
    session.delete(hold)
    session.commit()
