from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.cart import Cart
from app.models.cart_item import CartItem
from app.models.product import Product


def add_to_cart(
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

    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    if not cart:
        cart = Cart(
            user_id=current_user.id
        )
        db.add(cart)
        db.commit()
        db.refresh(cart)

    cart_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.product_id == data.product_id
    ).first()

    if cart_item:
        cart_item.quantity += data.quantity
    else:
        cart_item = CartItem(
            cart_id=cart.id,
            product_id=data.product_id,
            quantity=data.quantity
        )
        db.add(cart_item)

    db.commit()

    return {
        "message":
        "Product added to cart"
    }


def view_cart(
    current_user,
    db: Session
):

    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    if not cart:
        return []

    return cart.cart_items


def update_cart_quantity(
    cart_item_id,
    data,
    current_user,
    db: Session
):

    cart_item = db.query(CartItem).filter(
        CartItem.id == cart_item_id
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    cart_item.quantity = data.quantity

    db.commit()

    return {
        "message":
        "Cart updated successfully"
    }


def remove_from_cart(
    cart_item_id,
    db: Session
):

    cart_item = db.query(CartItem).filter(
        CartItem.id == cart_item_id
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    db.delete(cart_item)
    db.commit()

    return {
        "message":
        "Product removed from cart"
    }