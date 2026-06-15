from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.review_schema import (
    ReviewCreate
)

from app.services.review_service import (
    add_review,
    get_reviews
)

from app.utils.dependencies import (
    get_current_user
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)


@router.post("/add")
def create_review(
    data: ReviewCreate,
    db: Session = Depends(get_db),
    current_user=Depends(
        get_current_user
    )
):
    return add_review(
        data,
        current_user,
        db
    )


@router.get("/{product_id}")
def reviews(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_reviews(
        product_id,
        db
    )