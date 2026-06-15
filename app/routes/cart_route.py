from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.cart_schema import (
    AddCartSchema,
    UpdateCartSchema
)

from app.dependencies import get_current_user

from app.services.cart_service import (
    add_to_cart,
    view_cart,
    update_cart_quantity,
    remove_from_cart
)

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post("/add")
def add_cart(
    data: AddCartSchema,
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return add_to_cart(
        data,
        current_user,
        db
    )


@router.get("/view")
def get_cart(
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return view_cart(
        current_user,
        db
    )


@router.put("/update/{cart_item_id}")
def update_cart(
    cart_item_id: int,
    data: UpdateCartSchema,
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return update_cart_quantity(
        cart_item_id,
        data,
        current_user,
        db
    )


@router.delete("/remove/{cart_item_id}")
def remove_cart(
    cart_item_id: int,
    db: Session = Depends(get_db)
):
    return remove_from_cart(
        cart_item_id,
        db
    )