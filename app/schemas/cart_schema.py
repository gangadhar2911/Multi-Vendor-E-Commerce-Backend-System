from pydantic import BaseModel


class AddCartSchema(BaseModel):
    product_id: int
    quantity: int


class UpdateCartSchema(BaseModel):
    quantity: int


class CartResponseSchema(BaseModel):
    id: int
    product_id: int
    quantity: int

    class Config:
        from_attributes = True