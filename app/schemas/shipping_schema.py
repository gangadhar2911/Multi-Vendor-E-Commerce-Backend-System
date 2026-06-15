from pydantic import BaseModel


class ShippingSchema(BaseModel):
    order_id: int
    address: str
    city: str
    state: str
    pincode: str