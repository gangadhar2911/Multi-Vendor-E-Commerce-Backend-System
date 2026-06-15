from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)
from app.schemas.auth_schema import (
    RegisterSchema,
    LoginSchema,
    ChangePasswordSchema,
    RefreshTokenSchema,
    ForgotPasswordSchema,
    ResetPasswordSchema
)

from app.services.auth_service import (
    register_user,
    login_user,
    change_password,
    refresh_access_token,
    forgot_password,
    reset_password
)

from app.dependencies import (
    get_current_user,
    role_required
)

from app.core.role_checker import RoleChecker


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ==========================
# REGISTER
# ==========================
@router.post("/register")
def register(
    data: RegisterSchema,
    db: Session = Depends(get_db)
):
    return register_user(data, db)


# ==========================
# LOGIN
# ==========================
@router.post("/login")
def login(
    data: LoginSchema,
    db: Session = Depends(get_db)
):
    return login_user(data, db)


# ==========================
# CURRENT USER PROFILE
# ==========================
@router.get("/me")
def get_profile(
    current_user=Depends(get_current_user)
):
    return current_user


# ==========================
# ROLE BASED ROUTES
# ==========================
@router.get("/admin-only")
def admin_route(
    current_user=Depends(
        role_required([1])
    )
):
    return {
        "message": "Welcome Admin"
    }


@router.get("/vendor-only")
def vendor_route(
    current_user=Depends(
        role_required([2])
    )
):
    return {
        "message": "Welcome Vendor"
    }


@router.get("/customer-only")
def customer_route(
    current_user=Depends(
        role_required([3])
    )
):
    return {
        "message": "Welcome Customer"
    }


# ==========================
# CHANGE PASSWORD
# ==========================
@router.post("/change-password")
def update_password(
    data: ChangePasswordSchema,
    current_user=Depends(
        get_current_user
    ),
    db: Session = Depends(get_db)
):
    return change_password(
        data,
        current_user,
        db
    )


# ==========================
# REFRESH TOKEN
# ==========================
@router.post("/refresh-token")
def refresh_token(
    data: RefreshTokenSchema
):
    return refresh_access_token(
        data
    )


# ==========================
# FORGOT PASSWORD
# ==========================
@router.post("/forgot-password")
def forgot_password_api(
    data: ForgotPasswordSchema,
    db: Session = Depends(get_db)
):
    return forgot_password(
        data,
        db
    )


# ==========================
# RESET PASSWORD
# ==========================
@router.post("/reset-password")
def reset_password_api(
    data: ResetPasswordSchema,
    db: Session = Depends(get_db)
):
    return reset_password(
        data,
        db
    )


# ==========================
# ROLE CHECKER
# ==========================
admin_only = RoleChecker([1])
vendor_only = RoleChecker([2])
customer_only = RoleChecker([3])


# ==========================
# DASHBOARDS
# ==========================

@router.get("/admin-dashboard")
def admin_dashboard(
    current_user=Depends(admin_only)
):
    return {
        "message": "Welcome Admin"
    }

@router.get("/vendor-dashboard")
def vendor_dashboard(
    current_user=Depends(
        vendor_only
    )
):
    return {
        "message": "Welcome Vendor"
    }


@router.get("/customer-dashboard")
def customer_dashboard(
    current_user=Depends(
        customer_only
    )
):
    return {
        "message": "Welcome Customer"
    }