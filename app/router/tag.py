from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from app.database import db_dep
from app.models import Tag
from app.schemas.tag import TagCreateRequest, TagResponse
from app.utils import generate_slug

router = APIRouter(prefix="/tags", tags=["Tags"]) 

@router.post("/create/")
async def create_tag(session:db_dep, create_data:TagCreateRequest):
    tag  = Tag(
        name = create_data.name,
        slug = generate_slug(create_data.name),
    )
    session.add(tag)
    session.commit()
    session.refresh(tag)


    return tag

@router.get("/{slug}", response_model=list[TagResponse])
async def get_tags(session:db_dep, slug:str):
    stmt = select(Tag).where(Tag.slug.ilike(f"%{slug}%"))
    res = session.execute(stmt)
    tag = res.scalars().first()

    if not tag:
        raise HTTPException(status_code=404, detail="Tag name not found for slug")

    return tag


                             
    