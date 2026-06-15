from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from sqlalchemy.sql import func

from app.database import Base


class Shipping(Base):
    __tablename__ = "shipping"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    order_id = Column(
        Integer,
        ForeignKey("orders.id")
    )

    address = Column(
        Text
    )

    city = Column(
        String(100)
    )

    state = Column(
        String(100)
    )

    pincode = Column(
        String(20)
    )

    shipping_status = Column(
        String(100),
        default="Pending"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )