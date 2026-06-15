from sqlalchemy.orm import Session

from app.models.review import Review


def add_review(
    data,
    current_user,
    db: Session
):

    review = Review(
        product_id=data.product_id,
        customer_id=current_user.id,
        rating=data.rating,
        review_text=data.review_text
    )

    db.add(review)
    db.commit()
    db.refresh(review)

    return {
        "message":
        "Review added successfully"
    }


def get_reviews(
    product_id,
    db: Session
):
    return db.query(Review).filter(
        Review.product_id ==
        product_id
    ).all()