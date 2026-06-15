from pydantic import BaseModel


class ProductCreate(BaseModel):

    product_name: str
    description: str
    category_id: int
    price: float
    quantity: int


class ProductUpdate(BaseModel):

    product_name: str
    description: str
    category_id: int
    price: float
    quantity: int
    status: str