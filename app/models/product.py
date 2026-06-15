from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import ForeignKey

from app.database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name = Column(
        String(255)
    )

    description = Column(
        String(500)
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id")
    )

    price = Column(
        Float
    )

    quantity = Column(
        Integer
    )

    vendor_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    status = Column(
        String(100),
        default="active"
    )