from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.program import Program
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:
    @staticmethod
    def _ensure_program_owned(db: Session, owner_id: int, program_id: int) -> None:
        program = db.query(Program).filter(Program.id == program_id).first()
        if not program:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program not found.")
        if program.owner_id != owner_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden.")

    @staticmethod
    def create(db: Session, owner_id: int, payload: ProjectCreate) -> Project:
        ProjectService._ensure_program_owned(db, owner_id, payload.program_id)

        project = Project(
            program_id=payload.program_id,
            name=payload.name,
            description=payload.description,
            is_active=payload.is_active,
            owner_id=owner_id,
        )
        db.add(project)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Project name already exists in this program.",
            )
        db.refresh(project)
        return project

    @staticmethod
    def list(db: Session, owner_id: int, program_id: int | None = None) -> list[Project]:
        q = db.query(Project).filter(Project.owner_id == owner_id)
        if program_id is not None:
            q = q.filter(Project.program_id == program_id)
        return q.order_by(Project.id.desc()).all()

    @staticmethod
    def get(db: Session, owner_id: int, project_id: int) -> Project:
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found.")
        if project.owner_id != owner_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden.")
        return project

    @staticmethod
    def update(db: Session, owner_id: int, project_id: int, payload: ProjectUpdate) -> Project:
        project = ProjectService.get(db, owner_id, project_id)

        if payload.name is not None:
            project.name = payload.name
        if payload.description is not None:
            project.description = payload.description
        if payload.is_active is not None:
            project.is_active = payload.is_active

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Project name already exists in this program.",
            )
        db.refresh(project)
        return project

    @staticmethod
    def delete(db: Session, owner_id: int, project_id: int) -> None:
        project = ProjectService.get(db, owner_id, project_id)
        db.delete(project)
        db.commit()
