from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.product import Product


def add_product(
    data,
    db: Session,
    current_user
):

    product = Product(
        product_name=data.product_name,
        description=data.description,
        category_id=data.category_id,
        price=data.price,
        quantity=data.quantity,
        vendor_id=current_user.id
    )

    db.add(product)
    db.commit()

    return {
        "message":
        "Product added successfully"
    }


def get_all_products(
    db: Session
):

    return db.query(
        Product
    ).all()


def get_product_by_id(
    product_id,
    db: Session
):

    product = db.query(
        Product
    ).filter(
        Product.id ==
        product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


def update_product(
    product_id,
    data,
    db: Session
):

    product = db.query(
        Product
    ).filter(
        Product.id ==
        product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.product_name = (
        data.product_name
    )

    product.description = (
        data.description
    )

    product.category_id = (
        data.category_id
    )

    product.price = (
        data.price
    )

    product.quantity = (
        data.quantity
    )

    product.status = (
        data.status
    )

    db.commit()

    return {
        "message":
        "Product updated"
    }


def delete_product(
    product_id,
    db: Session
):

    product = db.query(
        Product
    ).filter(
        Product.id ==
        product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)
    db.commit()

    return {
        "message":
        "Product deleted"
    }