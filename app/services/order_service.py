from sqlalchemy.orm import Session
from app.models.order import Order
from app.models.order_item import OrderItem


def create_order(data, db: Session):

    total = 0

    new_order = Order(
        customer_id=data.customer_id,
        total_amount=0,
        order_status="Pending"
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    for item in data.items:
        total += item.price * item.quantity

        order_item = OrderItem(
            order_id=new_order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price=item.price
        )

        db.add(order_item)

    new_order.total_amount = total

    db.commit()

    return {
        "message": "Order created successfully",
        "order_id": new_order.id
    }