from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.wishlist import Wishlist
from app.models.product import Product


def add_to_wishlist(
    data,
    current_user,
    db: Session
):

    product = db.query(Product).filter(
        Product.id == data.product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    wishlist = Wishlist(
        user_id=current_user.id,
        product_id=data.product_id
    )

    db.add(wishlist)
    db.commit()

    return {
        "message":
        "Added to wishlist"
    }


def view_wishlist(
    current_user,
    db: Session
):
    return db.query(Wishlist).filter(
        Wishlist.user_id ==
        current_user.id
    ).all()


def remove_wishlist(
    wishlist_id,
    db: Session
):

    wishlist = db.query(
        Wishlist
    ).filter(
        Wishlist.id ==
        wishlist_id
    ).first()

    if not wishlist:
        raise HTTPException(
            status_code=404,
            detail="Wishlist item not found"
        )

    db.delete(wishlist)
    db.commit()

    return {
        "message":
        "Removed from wishlist"
    }