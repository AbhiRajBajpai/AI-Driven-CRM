from datetime import date

from backend.models import (
    Customer,
    Task
)


def get_dashboard_data(db):

    total_customers = db.query(
        Customer
    ).count()

    total_tasks = db.query(
        Task
    ).count()

    pending_tasks = db.query(
        Task
    ).filter(
        Task.status == "Pending"
    ).count()

    completed_tasks = db.query(
        Task
    ).filter(
        Task.status == "Completed"
    ).count()

    won_deals = db.query(
        Customer
    ).filter(
        Customer.lead_stage == "Won"
    ).count()

    lost_deals = db.query(
        Customer
    ).filter(
        Customer.lead_stage == "Lost"
    ).count()

    overdue_tasks = db.query(
        Task
    ).filter(
        Task.status == "Pending",
        Task.due_date < date.today()
    ).count()

    return {
        "total_customers": total_customers,
        "total_tasks": total_tasks,
        "pending_tasks": pending_tasks,
        "completed_tasks": completed_tasks,
        "won_deals": won_deals,
        "lost_deals": lost_deals,
        "overdue_tasks": overdue_tasks
    }