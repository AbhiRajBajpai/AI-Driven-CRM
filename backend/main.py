from fastapi import FastAPI

from database.database import engine
from backend.models import Base
from backend.routers.customers import router as customer_router
from backend.routers.auth import (
    router as auth_router
)

from backend.routers.notes import (
    router as notes_router
)

from backend.routers.tasks import (
    router as tasks_router
)

from backend.routers.dashboard import (
    router as dashboard_router
)

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(customer_router)
app.include_router(auth_router)
app.include_router(notes_router)
app.include_router(tasks_router)
app.include_router(
    dashboard_router
)

@app.get("/")
def home():
    return {
        "message": "AI CRM Backend Running"
    }