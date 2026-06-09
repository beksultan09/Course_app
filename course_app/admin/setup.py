from fastapi import FastAPI
from sqladmin import Admin
from course_app.database.db import engine
from course_app.admin.views import (UserAdmin,CourseAdmin,LessonAdmin,ProgressAdmin)


def setup_admin(app: FastAPI):
    admin = Admin(app, engine)
    admin.add_view(UserAdmin)
    admin.add_view(CourseAdmin)
    admin.add_view(LessonAdmin)
    admin.add_view(ProgressAdmin)

    return admin