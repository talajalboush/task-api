from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status

from app.models.program import Program
from app.schemas.program import ProgramCreate, ProgramUpdate


class ProgramService:
    @staticmethod
    def create(db: Session, owner_id: int, payload: ProgramCreate) -> Program:
        program = Program(
            name=payload.name,
            description=payload.description,
            is_active=payload.is_active,
            owner_id=owner_id,
        )
        db.add(program)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            # غالبًا name مكرر لنفس اليوزر
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Program name already exists for this user.",
            )
        db.refresh(program)
        return program

    @staticmethod
    def list(db: Session, owner_id: int, skip: int = 0, limit: int = 20) -> list[Program]:
        return (
            db.query(Program)
            .filter(Program.owner_id == owner_id)
            .order_by(Program.id.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    @staticmethod
    def _get_by_id(db: Session, program_id: int) -> Program | None:
        return db.query(Program).filter(Program.id == program_id).first()

    @staticmethod
    def get(db: Session, owner_id: int, program_id: int) -> Program:
        program = ProgramService._get_by_id(db, program_id)
        if not program:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Program not found.")
        if program.owner_id != owner_id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden.")
        return program

    @staticmethod
    def update(db: Session, owner_id: int, program_id: int, payload: ProgramUpdate) -> Program:
        program = ProgramService.get(db, owner_id, program_id)

        if payload.name is not None:
            program.name = payload.name
        if payload.description is not None:
            program.description = payload.description
        if payload.is_active is not None:
            program.is_active = payload.is_active

        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Program name already exists for this user.",
            )
        db.refresh(program)
        return program

    @staticmethod
    def delete(db: Session, owner_id: int, program_id: int) -> None:
        program = ProgramService.get(db, owner_id, program_id)
        db.delete(program)
        db.commit()
