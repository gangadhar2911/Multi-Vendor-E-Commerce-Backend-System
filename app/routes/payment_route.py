from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.payment_schema import PaymentSchema
from app.services.payment_service import create_payment

router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/pay")
def pay(data: PaymentSchema, db: Session = Depends(get_db)):
    return create_payment(data, db)