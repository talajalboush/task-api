from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.risk import Risk
from app.models.project import Project
from app.schemas.risk import RiskCreate, RiskUpdate


class RiskService:

    @staticmethod
    def _ensure_project_owned(db: Session, owner_id: int, project_id: int):
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            raise HTTPException(status_code=404, detail="Project not found")
        if project.owner_id != owner_id:
            raise HTTPException(status_code=403, detail="Forbidden")

    @staticmethod
    def create(db: Session, owner_id: int, payload: RiskCreate) -> Risk:
        RiskService._ensure_project_owned(db, owner_id, payload.project_id)

        risk = Risk(
            project_id=payload.project_id,
            title=payload.title,
            description=payload.description,
            owner_id=owner_id,
        )
        db.add(risk)
        db.commit()
        db.refresh(risk)
        return risk

    @staticmethod
    def list(db: Session, owner_id: int, project_id: int):
        return (
            db.query(Risk)
            .filter(Risk.owner_id == owner_id, Risk.project_id == project_id)
            .order_by(Risk.id.desc())
            .all()
        )

    @staticmethod
    def get(db: Session, owner_id: int, risk_id: int) -> Risk:
        risk = db.query(Risk).filter(Risk.id == risk_id).first()
        if not risk:
            raise HTTPException(status_code=404, detail="Risk not found")
        if risk.owner_id != owner_id:
            raise HTTPException(status_code=403, detail="Forbidden")
        return risk

    @staticmethod
    def update(db: Session, owner_id: int, risk_id: int, payload: RiskUpdate) -> Risk:
        risk = RiskService.get(db, owner_id, risk_id)

        if payload.title is not None:
            risk.title = payload.title
        if payload.description is not None:
            risk.description = payload.description
        if payload.status is not None:
            risk.status = payload.status

        db.commit()
        db.refresh(risk)
        return risk

    @staticmethod
    def delete(db: Session, owner_id: int, risk_id: int):
        risk = RiskService.get(db, owner_id, risk_id)
        db.delete(risk)
        db.commit()
