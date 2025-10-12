from pydantic import BaseModel
from typing import Optional, Literal

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: Literal["pending", "in_progress", "done"] = "pending"
    assigned_to: Optional[int] = None  # Employee ID

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    status: Optional[Literal["pending", "in_progress", "done"]]
    assigned_to: Optional[int]

class Task(TaskBase):
    id: int
