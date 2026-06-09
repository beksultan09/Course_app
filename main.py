from course_app.api import course, lessons, progress, users
from fastapi import FastAPI
import uvicorn
from course_app.admin.setup import setup_admin



shop_app = FastAPI(title='Course Project')
shop_app.include_router(users.user_router)
shop_app.include_router(course.course_router)
shop_app.include_router(lessons.lesson_router)
shop_app.include_router(progress.progress_router)
setup_admin(shop_app)


if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8001)