from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.category import Category


def create_category(data, db: Session):

    category = db.query(
        Category
    ).filter(
        Category.name == data.name
    ).first()

    if category:
        raise HTTPException(
            status_code=400,
            detail="Category already exists"
        )

    new_category = Category(
        name=data.name
    )

    db.add(new_category)
    db.commit()

    return {
        "message":
        "Category created successfully"
    }


def get_categories(
    db: Session
):

    return db.query(
        Category
    ).all()


def update_category(
    category_id,
    data,
    db: Session
):

    category = db.query(
        Category
    ).filter(
        Category.id ==
        category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    category.name = data.name

    db.commit()

    return {
        "message":
        "Category updated"
    }


def delete_category(
    category_id,
    db: Session
):

    category = db.query(
        Category
    ).filter(
        Category.id ==
        category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    db.delete(category)
    db.commit()

    return {
        "message":
        "Category deleted"
    }