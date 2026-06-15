from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.user import User
from app.config import settings


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="auth/login"
)


def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def get_current_user(
    token: str = Depends(
        oauth2_scheme
    ),
    db: Session = Depends(
        get_db
    )
):

    payload = jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[
            settings.ALGORITHM
        ]
    )

    email = payload.get("sub")

    user = db.query(User).filter(
        User.email == email
    ).first()

    return user