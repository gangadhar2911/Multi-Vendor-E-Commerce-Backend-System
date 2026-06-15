from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.order_schema import CreateOrderSchema
from app.services.order_service import create_order

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/create")
def create(data: CreateOrderSchema, db: Session = Depends(get_db)):
    return create_order(data, db)