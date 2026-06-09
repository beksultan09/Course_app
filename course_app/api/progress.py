from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from course_app.database.db import get_db
from course_app.database.models import Progress
from course_app.database.schema import (ProgressInputSchema,ProgressOutSchema)

progress_router = APIRouter(prefix="/progress",tags=["Progress"])


@progress_router.get("/", response_model=List[ProgressOutSchema])
async def list_progress(db: Session = Depends(get_db)):
    return db.query(Progress).all()


@progress_router.post("/", response_model=ProgressOutSchema)
async def create_progress(progress: ProgressInputSchema,db: Session = Depends(get_db)):
    progress_db = Progress(**progress.model_dump())

    db.add(progress_db)
    db.commit()
    db.refresh(progress_db)

    return progress_db


@progress_router.get("/{progress_id}/", response_model=ProgressOutSchema)
async def detail_progress(progress_id: int,db: Session = Depends(get_db)):
    progress_db = (db.query(Progress).filter(Progress.id == progress_id).first())

    if not progress_db:
        raise HTTPException(status_code=404,detail="Прогресс не найден")

    return progress_db


@progress_router.put("/{progress_id}/")
async def update_progress(progress_id: int,progress: ProgressInputSchema,db: Session = Depends(get_db)):
    progress_db = (db.query(Progress).filter(Progress.id == progress_id).first())

    if not progress_db:
        raise HTTPException(status_code=404,detail="Прогресс не найден")

    for key, value in progress.model_dump().items():
        setattr(progress_db, key, value)

    db.commit()
    db.refresh(progress_db)

    return {"message": "Прогресс обновлен"}


@progress_router.delete("/{progress_id}/")
async def delete_progress(progress_id: int,db: Session = Depends(get_db)):
    progress_db = (db.query(Progress).filter(Progress.id == progress_id).first())
    if not progress_db:
        raise HTTPException(status_code=404,detail="Прогресс не найден")
    db.delete(progress_db)
    db.commit()

    return {"message": "Прогресс удален"}