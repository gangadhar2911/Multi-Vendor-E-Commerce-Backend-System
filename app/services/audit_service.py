from sqlalchemy.orm import Session

from app.models.audit_log import (
    AuditLog
)


def create_audit_log(
    user_id,
    action,
    entity,
    db: Session
):

    log = AuditLog(
        user_id=user_id,
        action=action,
        entity=entity
    )

    db.add(log)
    db.commit()


def get_logs(
    db: Session
):

    return db.query(
        AuditLog
    ).all()