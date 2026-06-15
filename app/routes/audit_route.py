from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.services.audit_service import (
    get_logs
)

router = APIRouter(
    prefix="/audit",
    tags=["Audit Logs"]
)


@router.get("/logs")
def logs(
    db: Session = Depends(get_db)
):
    return get_logs(db)