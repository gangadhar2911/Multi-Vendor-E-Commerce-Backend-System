from pydantic import BaseModel
from typing import List


class OrderItemSchema(BaseModel):
    product_id: int
    quantity: int
    price: float


class CreateOrderSchema(BaseModel):
    customer_id: int
    items: List[OrderItemSchema]