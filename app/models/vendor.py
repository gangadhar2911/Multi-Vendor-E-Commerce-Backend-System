from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base


class Vendor(Base):

    __tablename__ = "vendors"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    business_name = Column(
        String(255)
    )

    gst_number = Column(
        String(255)
    )

    contact_number = Column(
        String(20)
    )

    address = Column(
        String(500)
    )

    status = Column(
        String(100),
        default="active"
    )

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    user = relationship(
        "User"
    )