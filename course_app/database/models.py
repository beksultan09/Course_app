from .db import Base
from sqlalchemy.orm import (Mapped,mapped_column,relationship)
from sqlalchemy import (Integer,String,Text,ForeignKey,Date,DateTime,Boolean)
from enum import Enum as PyEnum
from typing import List
from datetime import date, datetime


class RoleChoices(str, PyEnum):
    student = "student"
    teacher = "teacher"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    username: Mapped[str] = mapped_column(String(30),unique=True)
    email: Mapped[str] = mapped_column(String,unique=True)
    password: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String,default=RoleChoices.student)
    created_date: Mapped[date] = mapped_column(Date,default=date.today())
    user_courses: Mapped[List["Course"]] = relationship(back_populates="author",cascade="all, delete-orphan")
    user_progress: Mapped[List["Progress"]] = relationship(back_populates="user",cascade="all, delete-orphan")
    def __repr__(self):
        return self.username


class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    author: Mapped["User"] = relationship(User,back_populates="user_courses")
    lessons: Mapped[List["Lesson"]] = relationship(back_populates="course",cascade="all, delete-orphan")
    created_date: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)

    def __repr__(self):
        return self.title


class Lesson(Base):
    __tablename__ = "lessons"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    title: Mapped[str] = mapped_column(String(100))
    content: Mapped[str] = mapped_column(Text)
    course_id: Mapped[int] = mapped_column(ForeignKey("courses.id"))
    course: Mapped["Course"] = relationship(Course,back_populates="lessons")
    lesson_progress: Mapped[List["Progress"]] = relationship(back_populates="lesson",cascade="all, delete-orphan")

    def __repr__(self):
        return self.title


class Progress(Base):
    __tablename__ = "progress"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    lesson_id: Mapped[int] = mapped_column(ForeignKey("lessons.id"))
    is_completed: Mapped[bool] = mapped_column(Boolean,default=False)
    completed_date: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)
    user: Mapped["User"] = relationship(User,back_populates="user_progress")
    lesson: Mapped["Lesson"] = relationship(Lesson,back_populates="lesson_progress")

    def __repr__(self):
        return f"{self.user_id} - {self.lesson_id}"