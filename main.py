from fastapi import FastAPI 
from src.utils.db import Base, engine
from src.tasks.models import TaskModel
from src.tasks.router import tasks_routes

Base.metadata.create_all(engine)

app = FastAPI(title="Task Management App")

app.include_router(tasks_routes)