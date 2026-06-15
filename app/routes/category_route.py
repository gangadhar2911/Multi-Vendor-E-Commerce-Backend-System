from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate
)

from app.services.category_service import (
    create_category,
    get_categories,
    update_category,
    delete_category
)

router = APIRouter(
    prefix="/category",
    tags=["Category"]
)


@router.post("/create")
def create_category_api(
    data: CategoryCreate,
    db: Session = Depends(get_db)
):
    return create_category(
        data,
        db
    )


@router.get("/all")
def get_categories_api(
    db: Session = Depends(get_db)
):
    return get_categories(
        db
    )


@router.put("/update/{category_id}")
def update_category_api(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db)
):
    return update_category(
        category_id,
        data,
        db
    )


@router.delete("/delete/{category_id}")
def delete_category_api(
    category_id: int,
    db: Session = Depends(get_db)
):
    return delete_category(
        category_id,
        db
    )