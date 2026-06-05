from fastapi import APIRouter

from sqlalchemy.orm import Session

from database.database import SessionLocal

from backend.schemas import (
    NoteCreate,
    NoteUpdate
)

from backend.services.note_service import (
    create_note,
    get_customer_notes,
    update_note,
    delete_note
)

router = APIRouter()


@router.post("/customers/{customer_id}/notes")
def add_note(
    customer_id: int,
    note: NoteCreate
):

    db: Session = SessionLocal()

    result = create_note(
        db,
        note.content,
        customer_id
    )

    db.close()

    return result

@router.get("/customers/{customer_id}/notes")
def get_notes(
    customer_id: int
):

    db: Session = SessionLocal()

    result = get_customer_notes(
        db,
        customer_id
    )

    db.close()

    return result

@router.put("/notes/{note_id}")
def edit_note(
    note_id: int,
    note: NoteUpdate
):

    db: Session = SessionLocal()

    result = update_note(
        db,
        note_id,
        note.content
    )

    db.close()

    return result

@router.delete("/notes/{note_id}")
def remove_note(
    note_id: int
):

    db: Session = SessionLocal()

    result = delete_note(
        db,
        note_id
    )

    db.close()

    return result