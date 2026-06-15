from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.services.report_service import (
    admin_dashboard
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/admin-dashboard")
def dashboard(
    db: Session = Depends(get_db)
):
    return admin_dashboard(db)