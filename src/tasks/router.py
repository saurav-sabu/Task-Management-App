# Import FastAPI router and dependency system
from fastapi import APIRouter, Depends, status

# Import business logic layer (DB operations)
from src.tasks import controller

# Import request schema (input) and response schema (output)
from src.tasks.schemas import TaskSchema, TaskResponseSchema

# Import DB session provider function
from src.utils.db import get_db

# For returning list of tasks in response
from typing import List

# SQLAlchemy DB session type
from sqlalchemy.orm import Session


# Create router for task module
# All endpoints will start with: /tasks
tasks_routes = APIRouter(prefix="/tasks")


# ================= CREATE TASK =================
# Endpoint: POST /tasks/create
# Purpose: Create a new task
# response_model → ensures output matches TaskResponseSchema
# status_code → HTTP 201 = resource created
@tasks_routes.post(
    "/create",
    response_model=TaskResponseSchema,
    status_code=status.HTTP_201_CREATED
)
def create_task(body: TaskSchema, db: Session = Depends(get_db)):
    """
    body: Incoming JSON → validated & converted into TaskSchema object
    db: Database session automatically injected by FastAPI

    Flow:
    Request → Router → Controller → DB → Controller → Router → Response
    """

    # Call business logic function
    return controller.create_task(body, db)


# ================= GET ALL TASKS =================
# Endpoint: GET /tasks/get_all
# Purpose: Return list of all tasks
# List[TaskResponseSchema] → response is array of task objects
@tasks_routes.get(
    "/get_all",
    response_model=List[TaskResponseSchema],
    status_code=status.HTTP_200_OK
)
def get_all_tasks(db: Session = Depends(get_db)):
    """
    db: Injected database session

    Returns:
    [
        {task1},
        {task2},
        {task3}
    ]
    """

    return controller.get_all_tasks(db)


# ================= GET TASK BY ID =================
# Endpoint: GET /tasks/get_id/{task_id}
# Purpose: Return single task
# {task_id} → path parameter from URL
@tasks_routes.get(
    "/get_id/{task_id}",
    response_model=TaskResponseSchema,
    status_code=status.HTTP_200_OK
)
def get_id_task(task_id: int, db: Session = Depends(get_db)):
    """
    task_id: extracted from URL path
    db: DB session

    Example URL:
    /tasks/get_id/5
    """

    return controller.get_id_task(task_id, db)


# ================= UPDATE TASK =================
# Endpoint: PUT /tasks/update/{task_id}
# Purpose: Update existing task
# status 201 used here (updated successfully)
@tasks_routes.put(
    "/update/{task_id}",
    response_model=TaskResponseSchema,
    status_code=status.HTTP_201_CREATED
)
def update_task(task_id: int, body: TaskSchema, db: Session = Depends(get_db)):
    """
    task_id: ID of task to update
    body: new values (validated)
    db: DB session

    Example:
    PUT /tasks/update/3
    """

    return controller.update_task(task_id, body, db)


# ================= DELETE TASK =================
# Endpoint: DELETE /tasks/delete/{task_id}
# Purpose: Remove task from DB
# 204 → success but no response body
@tasks_routes.delete(
    "/delete/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """
    task_id: ID of task to delete
    db: DB session

    204 No Content → deletion successful
    """

    return controller.delete_task(task_id, db)
