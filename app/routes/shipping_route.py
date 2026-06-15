from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.shipping_schema import ShippingSchema
from app.services.shipping_service import create_shipping

router = APIRouter(prefix="/shipping", tags=["Shipping"])


@router.post("/create")
def create(data: ShippingSchema, db: Session = Depends(get_db)):
    return create_shipping(data, db)