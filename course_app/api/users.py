from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from course_app.database.db import get_db
from course_app.database.models import User
from course_app.database.schema import (UserInputSchema,UserOutSchema)

user_router = APIRouter(prefix="/users",tags=["Users"])


@user_router.get("/", response_model=List[UserOutSchema])
async def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@user_router.post("/", response_model=UserOutSchema)
async def create_user(user: UserInputSchema,db: Session = Depends(get_db)):
    user_db = User(**user.model_dump())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)

    return user_db


@user_router.get("/{user_id}/", response_model=UserOutSchema)
async def detail_user(user_id: int,db: Session = Depends(get_db)):
    user_db = (db.query(User).filter(User.id == user_id).first())

    if not user_db:
        raise HTTPException(status_code=404,detail="Пользователь не найден")

    return user_db


@user_router.put("/{user_id}/")
async def update_user(user_id: int,user: UserInputSchema,db: Session = Depends(get_db)):
    user_db = (db.query(User).filter(User.id == user_id).first())

    if not user_db:
        raise HTTPException(status_code=404,detail="Пользователь не найден")

    for key, value in user.model_dump().items():
        setattr(user_db, key, value)

    db.commit()
    db.refresh(user_db)

    return {"message": "Пользователь обновлен"}

@user_router.delete("/{user_id}/")
async def delete_user(user_id: int,db: Session = Depends(get_db)):
    user_db = (db.query(User).filter(User.id == user_id).first())
    if not user_db:
        raise HTTPException(status_code=404,detail="Пользователь не найден")

    db.delete(user_db)
    db.commit()

    return {"message": "Пользователь удален"}