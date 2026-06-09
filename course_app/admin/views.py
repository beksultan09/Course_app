from sqladmin import ModelView

from course_app.database.models import (User, Course, Lesson, Progress)


class UserAdmin(ModelView, model=User):
    column_list = [User.id, User.username, User.email, User.role, User.created_date]


class CourseAdmin(ModelView, model=Course):
    column_list = [Course.id, Course.title, Course.author_id, Course.created_date]


class LessonAdmin(ModelView, model=Lesson):
    column_list = [Lesson.id, Lesson.title, Lesson.course_id]


class ProgressAdmin(ModelView, model=Progress):
    column_list = [Progress.id, Progress.user_id, Progress.lesson_id,
                   Progress.is_completed, Progress.completed_date]