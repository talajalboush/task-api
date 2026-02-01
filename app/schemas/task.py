from pydantic import BaseModel
from typing import Literal, List
from datetime import datetime
from enum import Enum

# ========= Status =========

TaskStatus = Literal["todo", "in_progress", "done"]


class TaskStatusEnum(str, Enum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"


# ========= Update =========

class TaskUpdate(BaseModel):
    title: str | None = None
    status: TaskStatus | None = None


# ========= Output =========

class TaskOut(BaseModel):
    id: int
    title: str
    status: TaskStatusEnum
    created_at: datetime

    class Config:
        from_attributes = True


class TaskListResponse(BaseModel):
    items: List[TaskOut]
    total: int
    page: int
    limit: int
    pages: int

class TaskUpdate(BaseModel):
    title: str | None = None
    status: TaskStatus | None = None
    program_id: int | None = None

class TaskOut(BaseModel):
    id: int
    title: str
    status: TaskStatusEnum
    program_id: int | None
    created_at: datetime

    class Config:
        from_attributes = True


class TaskCreate(BaseModel):
    title: str
    program_id: int | None = None
