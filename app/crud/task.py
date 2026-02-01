from typing import Optional, Tuple, List
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.models.task import Task

def create_task(db: Session, owner_id: int, title: str, status: str) -> Task:
    task = Task(title=title, status=status, owner_id=owner_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_task_by_id(db: Session, task_id: int, owner_id: int) -> Task | None:
    return db.query(Task).filter(Task.id == task_id, Task.owner_id == owner_id).first()

def update_task(db: Session, task: Task, title: str | None, status: str | None) -> Task:
    if title is not None:
        task.title = title
    if status is not None:
        task.status = status
    db.commit()
    db.refresh(task)
    return task

def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()

def list_tasks(
    db: Session,
    owner_id: int,
    *,
    status: Optional[str] = None,
    q: Optional[str] = None,
    offset: int = 0,
    limit: int = 20,
) -> Tuple[List[Task], int]:
    stmt = select(Task).where(Task.owner_id == owner_id)

    if status:
        stmt = stmt.where(Task.status == status)

    if q:
        stmt = stmt.where(Task.title.ilike(f"%{q}%"))

    count_stmt = select(func.count()).select_from(stmt.subquery())
    total = db.execute(count_stmt).scalar_one()

    stmt = stmt.order_by(Task.id.desc()).offset(offset).limit(limit)
    items = db.execute(stmt).scalars().all()

    return items, total
