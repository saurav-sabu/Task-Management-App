# Import request schema (validated input from API)
from src.tasks.schemas import TaskSchema

# SQLAlchemy database session type
from sqlalchemy.orm import Session

# ORM model → represents "tasks" table in database
from src.tasks.models import TaskModel

# Used to raise HTTP errors (404, 400, etc.)
from fastapi import HTTPException


# ================= CREATE TASK =================
def create_task(body: TaskSchema, db: Session):
    """
    Create and store a new task in the database

    body: Pydantic object containing validated request data
    db: SQLAlchemy database session
    """

    # Convert Pydantic model → Python dict
    # Example:
    # body.title → "Learn FastAPI"
    # becomes → {"title": "Learn FastAPI", ...}
    data = body.model_dump()

    # Create ORM object (represents one DB row)
    new_task = TaskModel(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"]
    )

    # Stage object for insertion (not saved yet)
    db.add(new_task)

    # Execute INSERT in database
    db.commit()

    # Reload object from DB to get auto-generated values
    # Example: id assigned by DB
    db.refresh(new_task)

    # Return ORM object → FastAPI converts using response_model
    return new_task


# ================= GET ALL TASKS =================
def get_all_tasks(db: Session):
    """
    Retrieve all tasks from database
    """

    # SQL: SELECT * FROM tasks;
    tasks = db.query(TaskModel).all()

    # Returns list of ORM objects
    return tasks


# ================= GET TASK BY ID =================
def get_id_task(task_id: int, db: Session):
    """
    Retrieve single task using primary key
    """

    # Fetch by primary key
    # NOTE: .get() is legacy SQLAlchemy 1.x style
    task = db.query(TaskModel).get(task_id)

    # If task not found → raise HTTP 404
    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task Id not found"
        )

    return task


# ================= UPDATE TASK =================
def update_task(task_id: int, body: TaskSchema, db: Session):
    """
    Update an existing task in database
    """

    # Fetch existing record
    task = db.query(TaskModel).get(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task Id not found"
        )

    # Convert incoming data → dict
    body = body.model_dump()

    # Dynamically update fields in ORM object
    # setattr(obj, field, value) = obj.field = value
    for field, value in body.items():
        setattr(task, field, value)

    # Mark object as modified in session
    db.add(task)

    # Execute UPDATE query
    db.commit()

    # Reload latest DB state
    db.refresh(task)

    return task


# ================= DELETE TASK =================
def delete_task(task_id: int, db: Session):
    """
    Delete task from database
    """

    # Fetch record first
    task = db.query(TaskModel).get(task_id)

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task Id not found"
        )

    # Mark row for deletion
    db.delete(task)

    # Execute DELETE in DB
    db.commit()

    # Return None → router sends 204 No Content
    return None
