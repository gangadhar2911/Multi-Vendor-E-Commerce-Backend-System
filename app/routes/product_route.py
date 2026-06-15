from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.core.dependencies import (
    get_current_user
)

from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate
)

from app.services.product_service import (
    add_product,
    get_all_products,
    get_product_by_id,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/product",
    tags=["Product"]
)


@router.post("/add")
def add_product_api(
    data: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return add_product(
        data,
        db,
        current_user
    )


@router.get("/all")
def get_products_api(
    db: Session = Depends(get_db)
):
    return get_all_products(
        db
    )


@router.get("/{product_id}")
def get_product_api(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_product_by_id(
        product_id,
        db
    )


@router.put("/update/{product_id}")
def update_product_api(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db)
):
    return update_product(
        product_id,
        data,
        db
    )


@router.delete("/delete/{product_id}")
def delete_product_api(
    product_id: int,
    db: Session = Depends(get_db)
):
    return delete_product(
        product_id,
        db
    )