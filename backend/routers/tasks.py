from fastapi import APIRouter

from sqlalchemy.orm import Session

from database.database import SessionLocal

from backend.schemas import (TaskCreate,TaskCreate,
TaskUpdate
)


from backend.services.task_service import (
    create_task,
    get_customer_tasks,
    update_task,
    delete_task
)

router = APIRouter()


@router.post("/customers/{customer_id}/tasks")
def add_task(
    customer_id: int,
    task: TaskCreate
):

    db: Session = SessionLocal()

    result = create_task(
        db,
        task,
        customer_id
    )

    db.close()

    return result

@router.get("/customers/{customer_id}/tasks")
def get_tasks(
    customer_id: int
):

    db: Session = SessionLocal()

    result = get_customer_tasks(
        db,
        customer_id
    )

    db.close()

    return result

@router.put("/tasks/{task_id}")
def edit_task(
    task_id: int,
    task: TaskUpdate
):

    db: Session = SessionLocal()

    result = update_task(
        db,
        task_id,
        task
    )

    db.close()

    return result

@router.delete("/tasks/{task_id}")
def remove_task(
    task_id: int
):

    db: Session = SessionLocal()

    result = delete_task(
        db,
        task_id
    )

    db.close()

    return result