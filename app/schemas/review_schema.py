from pydantic import BaseModel


class ReviewCreate(BaseModel):
    product_id: int
    rating: int
    review_text: str