from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.vendor import Vendor


def create_vendor_profile(
    data,
    db: Session,
    current_user
):

    existing_vendor = db.query(
        Vendor
    ).filter(
        Vendor.user_id ==
        current_user.id
    ).first()

    if existing_vendor:
        raise HTTPException(
            status_code=400,
            detail="Vendor profile already exists"
        )

    vendor = Vendor(
        business_name=data.business_name,
        gst_number=data.gst_number,
        contact_number=data.contact_number,
        address=data.address,
        user_id=current_user.id
    )

    db.add(vendor)
    db.commit()
    db.refresh(vendor)

    return {
        "message":
        "Vendor profile created successfully"
    }


def get_vendor_profile(
    db: Session,
    current_user
):

    vendor = db.query(
        Vendor
    ).filter(
        Vendor.user_id ==
        current_user.id
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return vendor


def update_vendor_profile(
    data,
    db: Session,
    current_user
):

    vendor = db.query(
        Vendor
    ).filter(
        Vendor.user_id ==
        current_user.id
    ).first()

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    vendor.business_name = (
        data.business_name
    )

    vendor.gst_number = (
        data.gst_number
    )

    vendor.contact_number = (
        data.contact_number
    )

    vendor.address = (
        data.address
    )

    vendor.status = (
        data.status
    )

    db.commit()

    return {
        "message":
        "Vendor profile updated"
    }


def vendor_dashboard(
    current_user
):

    return {
        "message":
        f"Welcome Vendor {current_user.full_name}"
    }