from sqlalchemy.orm import Session
from app.models.payment import Payment


def create_payment(data, db: Session):

    payment = Payment(
        order_id=data.order_id,
        amount=data.amount,
        payment_method=data.payment_method,
        payment_status="Success"
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return {
        "message": "Payment successful",
        "payment_id": payment.id
    }