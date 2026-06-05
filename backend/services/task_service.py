from sqlalchemy.orm import Session

from backend.models import Task


def create_task(
    db: Session,
    task_data,
    customer_id: int
):

    task = Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        customer_id=customer_id,
        due_date=task_data.due_date
    )

    db.add(task)

    db.commit()

    db.refresh(task)

    return task


def get_customer_tasks(
    db: Session,
    customer_id: int
):
    return db.query(Task).filter(
        Task.customer_id == customer_id
    ).all()

def update_task(
    db: Session,
    task_id: int,
    task_data
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return None

    task.title = task_data.title
    task.description = task_data.description
    task.status = task_data.status
    task.priority = task_data.priority
    task.due_date = task_data.due_date

    db.commit()

    db.refresh(task)

    return task

def delete_task(
    db: Session,
    task_id: int
):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        return None

    db.delete(task)

    db.commit()

    return {
        "message": "Task deleted"
    }