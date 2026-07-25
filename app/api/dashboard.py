from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Appointment
from app.security.auth import get_current_admin

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"],
    dependencies=[Depends(get_current_admin)]
)


@router.get("/")
def dashboard(db: Session = Depends(get_db)):

    total = db.query(Appointment).count()

    pending = db.query(Appointment).filter(
        Appointment.status == "Pending"
    ).count()

    confirmed = db.query(Appointment).filter(
        Appointment.status == "Confirmed"
    ).count()

    completed = db.query(Appointment).filter(
        Appointment.status == "Completed"
    ).count()

    cancelled = db.query(Appointment).filter(
        Appointment.status == "Cancelled"
    ).count()

    return {
        "total": total,
        "pending": pending,
        "confirmed": confirmed,
        "completed": completed,
        "cancelled": cancelled
    }