from fastapi import APIRouter
from sqlalchemy.orm import Session

from database.database import SessionLocal

from backend.models import User
from backend.schemas import UserCreate


from backend.schemas import (
    UserCreate,
    UserLogin
)

from backend.services.auth_service import (
    hash_password,
    verify_password,
    create_access_token
)

from fastapi import Depends

from backend.dependencies import (
    get_current_user
)

router = APIRouter()


@router.post("/signup")
def signup(user: UserCreate):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        db.close()

        return {
            "error": "Email already exists"
        }

    new_user = User(
        full_name=user.full_name,
        email=user.email,
        hashed_password=hash_password(
            user.password
        )
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    db.close()

    return {
        "message": "User created successfully"
    }



@router.post("/login")
def login(user: UserLogin):

    db: Session = SessionLocal()

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user is None:

        db.close()

        return {
            "error": "Invalid credentials"
        }

    if not verify_password(
        user.password,
        existing_user.hashed_password
    ):

        db.close()

        return {
            "error": "Invalid credentials"
        }

    token = create_access_token(
        existing_user.email
    )

    db.close()

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.get("/profile")
def profile(
    current_user: str = Depends(
        get_current_user
    )
):

    return {
        "message": "Protected Route Accessed",
        "current_user": current_user
    }