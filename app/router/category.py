from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import session
from app.models import Category
from app.database import db_dep
from app.schemas import CategoryCreateRequest, CategoryListResponse, CategoryUpdateRequest
from app.utils import generate_slug

router = APIRouter(prefix="/category", tags=["Categories"])

@router.get("/", response_model=list[CategoryListResponse])
async def get_categories(session:db_dep,  is_active:bool | None = None):
    stmt = select(Category)

    if is_active is not None:
        stmt = stmt.where(Category.is_active == is_active)
    """
    -- is_active=true bo'lsa
    SELECT * FROM categories 
    WHERE is_active = true 
    ORDER BY created_at DESC;

    -- is_active berilmasa
    SELECT * FROM categories 
    ORDER BY created_at DESC;
    """

    stmt = stmt.order_by(Category.created_at.desc())
    res = session.execute(stmt)
    return res.scalars().all()


@router.get("/{slug}/", response_model=list[CategoryListResponse])
async def get_sulg(session:db_dep, slug:str):
    stmt = select(Category).where(Category.slug.ilike(f"%{slug}%"))
    res = session.execute(stmt)
    path = res.scalar().first()

    if not path:
        HTTPException(status_code=404, detail="Slug not found")
    
    return path

@router.post("/create/")
async def category_create(session:db_dep, creat_data:CategoryCreateRequest):
    category = Category(
        name = creat_data.name,
        slug = generate_slug(creat_data.slug)
    )
    session.add(category)
    session.commit()
    session.refresh(category)

    return category

@router.patch("/")
async def category_update(session:db_dep, category_id:int, update_date:CategoryUpdateRequest):
    stmt = select(Category).where(Category.id == category_id)
    res = session.execute(stmt)
    hold = res.scalar().first()

    if not hold:
        HTTPException(status_code=404, detail="Category not found")

    if update_date.name:
        hold.name = update_date.name

    if update_date.slug:
        hold.slug = update_date.slug

    session.commit()
    session.refresh(hold)

    return hold

@router.patch("/")
async def category_update(session:db_dep, category_id:int, update_date:CategoryUpdateRequest):
    stmt = select(Category).where(Category.id == category_id)
    res = session.execute(stmt)
    hold = res.scalar().first()

    if not hold:
        HTTPException(status_code=404, detail="Category not found")

    if update_date.name:
        hold.name = update_date.name

    if update_date.slug:
        hold.slug = update_date.slug

    session.commit()
    session.refresh(hold)

    return hold


@router.delete("/", status_code=204)
async def category_delete(session:db_dep, category_id:int):
    stmt = select(Category).where(Category.id == category_id)
    res = session.execute(stmt)
    hold = res.scalar().first()

    if not hold:
        raise HTTPException(status_code=404, detail="Category_id not found")
    session.delete(hold)
    session.commit()


    