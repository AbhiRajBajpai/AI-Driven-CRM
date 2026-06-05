from sqlalchemy.orm import Session

from backend.models import Note


def create_note(
    db: Session,
    content: str,
    customer_id: int
):

    note = Note(
        content=content,
        customer_id=customer_id
    )

    db.add(note)

    db.commit()

    db.refresh(note)

    return note


def get_customer_notes(
    db: Session,
    customer_id: int
):

    return db.query(Note).filter(
        Note.customer_id == customer_id
    ).all()    

def update_note(
    db: Session,
    note_id: int,
    content: str
):

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        return None

    note.content = content

    db.commit()

    db.refresh(note)

    return note

def delete_note(
    db: Session,
    note_id: int
):

    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        return None

    db.delete(note)

    db.commit()

    return {
        "message": "Note deleted"
    }