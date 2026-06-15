from sqlalchemy.orm import Session
from app.models.shipping import Shipping


def create_shipping(data, db: Session):

    shipping = Shipping(
        order_id=data.order_id,
        address=data.address,
        city=data.city,
        state=data.state,
        pincode=data.pincode,
        shipping_status="Processing"
    )

    db.add(shipping)
    db.commit()
    db.refresh(shipping)

    return {
        "message": "Shipping created",
        "shipping_id": shipping.id
    }