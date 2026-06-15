from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db
from app.services.search_service import (
    search_products
)

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/products")
def search(
    keyword: str,
    db: Session = Depends(get_db)
):
    return search_products(
        keyword,
        db
    )