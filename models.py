from pydantic import BaseModel, ConfigDict
from typing import Optional


# It defines the shape of the data when creating or updating a todo.
class TodoModel(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoDB(TodoModel):
    id: str
    
    model_config = ConfigDict(from_attributes=True)
