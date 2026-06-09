from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from course_app.database.db import get_db
from course_app.database.models import Lesson
from course_app.database.schema import (LessonOutSchema,LessonInputSchema)

lesson_router = APIRouter(prefix="/lessons",tags=["Lessons"])


@lesson_router.get("/", response_model=List[LessonInputSchema])
async def list_lessons(
    db: Session = Depends(get_db)):
    return db.query(Lesson).all()


@lesson_router.post("/", response_model=LessonInputSchema)
async def create_lesson(lesson: LessonOutSchema,db: Session = Depends(get_db)):
    lesson_db = Lesson(**lesson.model_dump())

    db.add(lesson_db)
    db.commit()
    db.refresh(lesson_db)

    return lesson_db


@lesson_router.get("/{lesson_id}/", response_model=LessonInputSchema)
async def detail_lesson(lesson_id: int,db: Session = Depends(get_db)):
    lesson_db = (db.query(Lesson).filter(Lesson.id == lesson_id).first())

    if not lesson_db:
        raise HTTPException(status_code=404,detail="Урок не найден")

    return lesson_db


@lesson_router.put("/{lesson_id}/")
async def update_lesson(lesson_id: int,lesson: LessonOutSchema,db: Session = Depends(get_db)):
    lesson_db = (db.query(Lesson).filter(Lesson.id == lesson_id).first())

    if not lesson_db:
        raise HTTPException(status_code=404,detail="Урок не найден")

    for key, value in lesson.model_dump().items():
        setattr(lesson_db, key, value)

    db.commit()
    db.refresh(lesson_db)

    return {"message": "Урок обновлен"}


@lesson_router.delete("/{lesson_id}/")
async def delete_lesson(lesson_id: int,db: Session = Depends(get_db)):
    lesson_db = (db.query(Lesson).filter(Lesson.id == lesson_id).first())

    if not lesson_db:
        raise HTTPException(status_code=404,detail="Урок не най")

    db.delete(lesson_db)
    db.commit()
    return {"message": "Урок удален"}