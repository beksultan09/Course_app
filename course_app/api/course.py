from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from course_app.database.db import SessionLocal
from course_app.database.models import Course
from course_app.database.schema import (CourseInputSchema,CourseOutSchema)

course_router = APIRouter(prefix="/courses",tags=["Courses"])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@course_router.get("/", response_model=List[CourseInputSchema])
async def list_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()


@course_router.post("/", response_model=CourseInputSchema)
async def create_course(course: CourseOutSchema,db: Session = Depends(get_db)):
    course_db = Course(**course.model_dump())
    db.add(course_db)
    db.commit()
    db.refresh(course_db)

    return course_db


@course_router.get("/{course_id}/", response_model=CourseInputSchema)
async def detail_course(
    course_id: int,
    db: Session = Depends(get_db)):
    course_db = (db.query(Course).filter(Course.id == course_id).first())

    if not course_db:
        raise HTTPException(status_code=404,detail="Курс не найден")

    return course_db


@course_router.put("/{course_id}/")
async def update_course(course_id: int,course: CourseOutSchema,db: Session = Depends(get_db)):
    course_db = (db.query(Course).filter(Course.id == course_id).first())

    if not course_db:
        raise HTTPException(status_code=404,detail="Курс не найден")

    for key, value in course.model_dump().items():
        setattr(course_db, key, value)

    db.commit()
    db.refresh(course_db)

    return {"message": "Курс обновлен"}


@course_router.delete("/{course_id}/")
async def delete_course(course_id: int,db: Session = Depends(get_db)):
    course_db = (db.query(Course).filter(Course.id == course_id).first())
    if not course_db:
        raise HTTPException(status_code=404,detail="Курс не найден")

    db.delete(course_db)
    db.commit()

    return {"message": "Курс удален"}