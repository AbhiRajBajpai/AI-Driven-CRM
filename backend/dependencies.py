from fastapi import Depends
from fastapi import HTTPException

from fastapi.security import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials

from jose import jwt
from jose import JWTError

from backend.auth_config import (
    SECRET_KEY,
    ALGORITHM
)

from sqlalchemy.orm import Session

from database.database import SessionLocal

from backend.models import User

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials
    print("TOKEN RECEIVED:", token)

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        return email

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
    

def get_current_user_db(
    email: str = Depends(
        get_current_user
    )
):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == email
    ).first()

    db.close()

    return user    