from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.schemas.wishlist_schema import WishlistSchema

from app.services.wishlist_service import (
    add_to_wishlist,
    view_wishlist,
    remove_wishlist
)

router = APIRouter(
    prefix="/wishlist",
    tags=["Wishlist"]
)


@router.post("/add")
def add_wishlist(
    data: WishlistSchema,
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return add_to_wishlist(
        data,
        current_user,
        db
    )


@router.get("/view")
def get_wishlist(
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return view_wishlist(
        current_user,
        db
    )


@router.delete("/remove/{wishlist_id}")
def delete_wishlist(
    wishlist_id: int,
    db: Session = Depends(get_db)
):
    return remove_wishlist(
        wishlist_id,
        db
    )