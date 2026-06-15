from sqlalchemy.orm import Session

from app.models.product import Product


def stock_in(
    data,
    db: Session
):

    product = db.query(Product).filter(
        Product.id ==
        data.product_id
    ).first()

    if not product:
        return {
            "message":
            "Product not found"
        }

    product.quantity += data.quantity

    db.commit()

    return {
        "message":
        "Stock added successfully"
    }


def stock_out(
    data,
    db: Session
):

    product = db.query(Product).filter(
        Product.id ==
        data.product_id
    ).first()

    if not product:
        return {
            "message":
            "Product not found"
        }

    if product.quantity < data.quantity:
        return {
            "message":
            "Insufficient stock"
        }

    product.quantity -= data.quantity

    db.commit()

    return {
        "message":
        "Stock removed successfully"
    }


def low_stock_products(
    db: Session
):

    return db.query(Product).filter(
        Product.quantity < 5
    ).all()