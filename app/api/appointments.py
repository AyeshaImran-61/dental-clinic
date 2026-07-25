from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.models import Appointment
from app.schemas.appointment import AppointmentCreate, AppointmentResponse
from app.utils.logger import logger

router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"]
)


@router.post("/", response_model=AppointmentResponse)
def create_appointment(
    appointment: AppointmentCreate,
    db: Session = Depends(get_db)
):
    new_appointment = Appointment(
        full_name=appointment.full_name,
        phone=appointment.phone,
        preferred_date=appointment.preferred_date,
        preferred_time=appointment.preferred_time,
        reason=appointment.reason,
    )
    logger.info(
    f"New appointment created: {appointment.full_name}"
)
    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    return new_appointment


@router.get("/", response_model=list[AppointmentResponse])
def get_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()