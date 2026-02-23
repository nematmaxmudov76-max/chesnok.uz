from typing import Annotated
from pathlib import Path
import shutil


from fastapi import APIRouter, Depends, HTTPException, Header, Form, UploadFile, File
from sqlalchemy import select
from app.database import db_dep
from app.exception import ToxirPcBroken
from app.models import User, Media
from app.config import settings


router = APIRouter(prefix="/file_form", tags=["File+Form"])


@router.post("/uploadfile/")
async def create_upload_file(file: UploadFile, db: db_dep):
    if file.size > 1024 * 1024 * 2:
        raise HTTPException(status_code=400, detail="File size exceeds 2MB limit")

    file_ext = Path(file.filename).suffix.lower()
    if file_ext not in [".jpg", ".jpeg", ".png"]:
        raise HTTPException(
            status_code=400, detail="Invalid file type. Only JPG and PNG are allowed."
        )

    path = Path(settings.MEDIA_PATH)
    path.mkdir(exist_ok=True)
    res = path / file.filename
    with open(res, "wb") as f:
        shutil.copyfileobj(file.file, f)

    image = Media(url=f"settings.MEDIA_URL/{file.filename}")
    db.add(image)
    db.commit()
    db.refresh(image)

    return {"media_id": image.id, "url": image.url}


@router.get("/exc/")
async def test_excpeption():
    raise ToxirPcBroken("Toxir PC is broken!!")
