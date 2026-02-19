from pydantic import BaseModel, Field

# Define a Pydantic model for task validation and serialization
class TaskSchema(BaseModel):
    # Required field: task title with description
    title: str = Field(description="Title of the task")
    
    # Required field: task details/description
    description: str = Field(description="Description of the task")
    
    # Optional field: completion status, defaults to False if not provided
    is_completed: bool = Field(description="Status of the task", default=False)


class TaskResponseSchema(BaseModel):
    id: int
    title: str
    description: str
    is_completed: bool
