from fastapi import APIRouter
from sqlalchemy.orm import Session

from database.database import SessionLocal
from backend.services.customer_service import (
    create_customer,
    get_user_customers,
    get_pipeline,
    update_lead_stage
)

from backend.schemas import CustomerCreate, LeadStageUpdate

from fastapi import Depends

from backend.dependencies import (
    get_current_user_db
)

router = APIRouter()


@router.get("/customers")
def customers(
    current_user=Depends(
        get_current_user_db
    )
):
    db: Session = SessionLocal()

    result = get_user_customers(
    db,
    current_user.id
)

    db.close()

    return result

@router.post("/customers")
def create_customer_route(
    customer: CustomerCreate,
    current_user=Depends(
        get_current_user_db
    )
):

    db: Session = SessionLocal()

    result = create_customer(
        db,
        customer,
        current_user.id
    )

    db.close()

    return result

@router.put("/customers/{customer_id}/stage")
def update_customer_stage(
    customer_id: int,
    stage_data: LeadStageUpdate
):

    db: Session = SessionLocal()

    result = update_lead_stage(
        db,
        customer_id,
        stage_data.lead_stage
    )

    db.close()

    return result

@router.get("/pipeline")
def pipeline():

    db: Session = SessionLocal()

    result = get_pipeline(db)

    db.close()

    return result