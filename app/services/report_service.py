from sqlalchemy.orm import Session

from app.models.user import User
from app.models.vendor import Vendor
from app.models.product import Product
from app.models.order import Order


def admin_dashboard(
    db: Session
):

    total_users = db.query(
        User
    ).count()

    total_vendors = db.query(
        Vendor
    ).count()

    total_products = db.query(
        Product
    ).count()

    total_orders = db.query(
        Order
    ).count()

    return {
        "total_users":
        total_users,

        "total_vendors":
        total_vendors,

        "total_products":
        total_products,

        "total_orders":
        total_orders
    }