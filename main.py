from fastapi import FastAPI
from src.user.utils.db import engin,Base
from src.user.tasks.router import task_routes
from src.user.router import user_routes

Base.metadata.create_all(engin)
app=FastAPI(title="This is my Task Management Application")
app.include_router(task_routes)
app.include_router(user_routes)




