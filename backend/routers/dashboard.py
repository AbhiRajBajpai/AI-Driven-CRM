from fastapi import APIRouter

from sqlalchemy.orm import Session

from database.database import SessionLocal

from backend.services.dashboard_service import (
    get_dashboard_data
)

router = APIRouter()


@router.get("/dashboard")
def dashboard():

    db: Session = SessionLocal()

    result = get_dashboard_data(db)

    db.close()

    return result