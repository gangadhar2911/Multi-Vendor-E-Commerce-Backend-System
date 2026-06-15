from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.dependencies import get_current_user

from app.schemas.vendor_schema import VendorCreate, VendorUpdate

from app.services.vendor_service import (
    create_vendor_profile,
    get_vendor_profile,
    update_vendor_profile,
    vendor_dashboard
)

router = APIRouter(
    prefix="/vendor",
    tags=["Vendor"]
)


# =========================
# CREATE VENDOR PROFILE
# =========================
@router.post("/create-profile")
def create_profile(
    data: VendorCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return create_vendor_profile(data, db, current_user)


# =========================
# GET VENDOR PROFILE
# =========================
@router.get("/profile")
def get_profile(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_vendor_profile(db, current_user)


# =========================
# UPDATE VENDOR PROFILE
# =========================
@router.put("/update-profile")
def update_profile(
    data: VendorUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return update_vendor_profile(data, db, current_user)


# =========================
# VENDOR DASHBOARD
# =========================
@router.get("/dashboard")
def dashboard(
    current_user=Depends(get_current_user)
):
    return vendor_dashboard(current_user)