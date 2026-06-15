from sqlalchemy.orm import Session

from app.models.product import Product


def search_products(
    keyword,
    db: Session
):

    return db.query(Product).filter(
        Product.product_name
        .icontains(keyword)
    ).all()