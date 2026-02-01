from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.schemas.risk import RiskCreate, RiskUpdate, RiskResponse
from app.services.risk_service import RiskService

router = APIRouter(prefix="/risks", tags=["Risks"])


@router.post("", response_model=RiskResponse, status_code=status.HTTP_201_CREATED)
def create_risk(
    payload: RiskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return RiskService.create(db, current_user.id, payload)


@router.get("", response_model=list[RiskResponse])
def list_risks(
    project_id: int = Query(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return RiskService.list(db, current_user.id, project_id)


@router.get("/{risk_id}", response_model=RiskResponse)
def get_risk(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return RiskService.get(db, current_user.id, risk_id)


@router.put("/{risk_id}", response_model=RiskResponse)
def update_risk(
    risk_id: int,
    payload: RiskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return RiskService.update(db, current_user.id, risk_id, payload)


@router.delete("/{risk_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_risk(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    RiskService.delete(db, current_user.id, risk_id)
    return None
