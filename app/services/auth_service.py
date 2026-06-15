from sqlalchemy.orm import Session
from fastapi import HTTPException
from jose import jwt

from app.models.user import User
from app.core.security import (
    hash_password,
    verify_password
)
from app.core.auth import (
    create_access_token,
    create_refresh_token
)
from app.config import settings


def register_user(
    data,
    db: Session
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        full_name=data.full_name,
        email=data.email,
        password=hash_password(
            data.password
        ),
        role_id=data.role_id
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message":
        "User registered successfully"
    }


def login_user(
    data,
    db: Session
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        data.password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token(
        {
            "sub": user.email,
            "user_id": user.id,
            "role_id": user.role_id
        }
    )

    refresh_token = create_refresh_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token":
        access_token,

        "refresh_token":
        refresh_token,

        "token_type":
        "bearer"
    }


def change_password(
    data,
    current_user,
    db: Session
):

    if not verify_password(
        data.old_password,
        current_user.password
    ):
        raise HTTPException(
            status_code=400,
            detail="Old password incorrect"
        )

    current_user.password = hash_password(
        data.new_password
    )

    db.commit()

    return {
        "message":
        "Password changed successfully"
    }


def refresh_access_token(
    data
):

    try:

        payload = jwt.decode(
            data.refresh_token,
            settings.SECRET_KEY,
            algorithms=[
                settings.ALGORITHM
            ]
        )

        email = payload.get(
            "sub"
        )

        if not email:
            raise HTTPException(
                status_code=401,
                detail="Invalid refresh token"
            )

        new_access_token = create_access_token(
            {
                "sub": email
            }
        )

        return {
            "access_token":
            new_access_token
        }

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )
    
def forgot_password(
    data,
    db: Session
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message":
        "User verified. Reset password allowed"
    }


def reset_password(
    data,
    db: Session
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(
        data.new_password
    )

    db.commit()

    return {
        "message":
        "Password reset successfully"
    }