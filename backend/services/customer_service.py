from sqlalchemy.orm import Session

from backend.models import Customer


def get_all_customers(db: Session):
    return db.query(Customer).all()

def create_customer(
    db: Session,
    customer_data,
    owner_id: int
):

    new_customer = Customer(
        name=customer_data.name,
        email=customer_data.email,
        company=customer_data.company,
        owner_id=owner_id,
        lead_stage="New Lead"
 )

    db.add(new_customer)

    db.commit()

    db.refresh(new_customer)

    return new_customer

def get_user_customers(
    db: Session,
    owner_id: int
):
    return db.query(Customer).filter(
        Customer.owner_id == owner_id
    ).all()

def update_lead_stage(
    db: Session,
    customer_id: int,
    lead_stage
):

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        return None

    customer.lead_stage = lead_stage

    db.commit()

    db.refresh(customer)

    return customer

def get_pipeline(db: Session):

    customers = db.query(Customer).all()

    pipeline = {
        "New Lead": [],
        "Contacted": [],
        "Qualified": [],
        "Proposal Sent": [],
        "Won": [],
        "Lost": []
    }

    for customer in customers:
        pipeline[
            customer.lead_stage
        ].append(customer.company)

    return pipeline