# Import the Base class from the database utility module
# This Base class is used to create SQLAlchemy ORM models
from src.utils.db import Base

# Import SQLAlchemy ORM type hints and column mapping utilities
# Mapped: Type hint for mapped attributes in the model
# mapped_column: Function to define database columns with type hints
from sqlalchemy.orm import Mapped, mapped_column

# Import SQLAlchemy column data types used in this model
# Integer: For integer values
# String: For text/string values
# Boolean: For true/false values
from sqlalchemy import Integer, String, Boolean


class TaskModel(Base):
    """
    TaskModel represents a task/todo item stored in the database.
    Inherits from Base to become a SQLAlchemy ORM model.
    """

    # __tablename__: Specifies the actual database table name
    __tablename__ = "user_tasks"

    # id: Unique identifier for each task
    # Mapped[int]: Type hint indicating this is an integer field
    # mapped_column(): Defines the database column
    # primary_key=True: Makes this column the primary key (unique identifier)
    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    # title: The name/title of the task
    # Mapped[str]: Type hint indicating this is a string field
    title: Mapped[str] = mapped_column(String)

    # description: Detailed description of what the task is about
    # Mapped[str]: Type hint indicating this is a string field
    description: Mapped[str] = mapped_column(String)

    # is_completed: Tracks whether the task is finished or not
    # Mapped[bool]: Type hint indicating this is a boolean field (True/False)
    # default=False: New tasks are created as incomplete by default
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False)