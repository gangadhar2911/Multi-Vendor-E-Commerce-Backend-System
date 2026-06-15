from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.inventory_schema import (
    InventoryUpdate
)

from app.services.inventory_service import (
    stock_in,
    stock_out,
    low_stock_products
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)


@router.post("/stock-in")
def add_stock(
    data: InventoryUpdate,
    db: Session = Depends(get_db)
):
    return stock_in(
        data,
        db
    )


@router.post("/stock-out")
def remove_stock(
    data: InventoryUpdate,
    db: Session = Depends(get_db)
):
    return stock_out(
        data,
        db
    )


@router.get("/low-stock")
def low_stock(
    db: Session = Depends(get_db)
):
    return low_stock_products(db)