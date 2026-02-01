from math import ceil
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.api.deps import get_current_user
from app.schemas.task import TaskUpdate, TaskOut
from app.crud import task as task_crud
from app.models.user import User
from app.schemas.task import TaskListResponse, TaskStatus


router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.patch("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = task_crud.get_task_by_id(db, task_id, current_user.id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_crud.update_task(db, task, payload.title, payload.status)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    task = task_crud.get_task_by_id(db, task_id, current_user.id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task_crud.delete_task(db, task)
    return None


@router.get("", response_model=TaskListResponse)
def get_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: TaskStatus | None = None,
    q: str | None = None,
):
    offset = (page - 1) * limit

    items, total = task_crud.list_tasks(
        db,
        current_user.id,
        status=status,
        q=q,
        offset=offset,
        limit=limit,
    )

    pages = ceil(total / limit) if total else 1

    return TaskListResponse(
        items=items,
        total=total,
        page=page,
        limit=limit,
        pages=pages,
    )

