from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date, datetime



class UserInputSchema(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str = "student"


class UserOutSchema(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str
    created_date: date



class CourseInputSchema(BaseModel):
    title: str
    description: str
    author_id: int


class CourseOutSchema(BaseModel):
    id: int
    title: str
    description: str
    author_id: int
    created_date: datetime





class LessonInputSchema(BaseModel):
    title: str
    content: str
    course_id: int


class LessonOutSchema(BaseModel):
    id: int
    title: str
    content: str
    course_id: int




class ProgressInputSchema(BaseModel):
    user_id: int
    lesson_id: int
    is_completed: bool = False


class ProgressOutSchema(BaseModel):
    id: int
    user_id: int
    lesson_id: int
    is_completed: bool
    completed_date: datetime

