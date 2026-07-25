from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import csv

from app.database.database import get_db
from app.database.models import Appointment
from app.schemas.status import AppointmentStatusUpdate
from app.security.auth import get_current_admin
from app.utils.logger import logger


router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(get_current_admin)]
)


# =====================================================
# Get Appointments (Pagination)
# =====================================================

@router.get("/appointments")
def get_appointments(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    total = db.query(Appointment).count()

    appointments = (
        db.query(Appointment)
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "appointments": appointments
    }


# =====================================================
# Update Appointment Status
# =====================================================

@router.put("/appointments/{appointment_id}")
def update_status(
    appointment_id: int,
    data: AppointmentStatusUpdate,
    db: Session = Depends(get_db)
):
    appointment = (
        db.query(Appointment)
        .filter(Appointment.id == appointment_id)
        .first()
    )

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    appointment.status = data.status

    db.commit()
    db.refresh(appointment)

    return {
        "message": "Appointment updated successfully",
        "appointment": appointment
    }
    logger.info(
    f"Appointment {appointment.id} updated to {appointment.status}"
)

# =====================================================
# Dashboard Statistics
# =====================================================

@router.get("/dashboard")
def dashboard(
    db: Session = Depends(get_db)
):
    total = db.query(Appointment).count()

    pending = (
        db.query(Appointment)
        .filter(Appointment.status == "Pending")
        .count()
    )

    confirmed = (
        db.query(Appointment)
        .filter(Appointment.status == "Confirmed")
        .count()
    )

    completed = (
        db.query(Appointment)
        .filter(Appointment.status == "Completed")
        .count()
    )

    cancelled = (
        db.query(Appointment)
        .filter(Appointment.status == "Cancelled")
        .count()
    )

    return {
        "total_appointments": total,
        "pending": pending,
        "confirmed": confirmed,
        "completed": completed,
        "cancelled": cancelled
    }


# =====================================================
# Search Appointments
# =====================================================

@router.get("/appointments/search")
def search_appointments(
    name: str | None = Query(None),
    phone: str | None = Query(None),
    status: str | None = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Appointment)

    if name:
        query = query.filter(
            Appointment.full_name.ilike(f"%{name}%")
        )

    if phone:
        query = query.filter(
            Appointment.phone.ilike(f"%{phone}%")
        )

    if status:
        query = query.filter(
            Appointment.status == status
        )

    return query.all()


# =====================================================
# Delete Appointment
# =====================================================

@router.delete("/appointments/{appointment_id}")
def delete_appointment(
    appointment_id: int,
    db: Session = Depends(get_db)
):
    appointment = (
        db.query(Appointment)
        .filter(Appointment.id == appointment_id)
        .first()
    )

    if not appointment:
        raise HTTPException(
            status_code=404,
            detail="Appointment not found"
        )

    db.delete(appointment)
    db.commit()

    return {
        "message": "Appointment deleted successfully"
    }
    logger.info(
    f"Appointment {appointment.id} deleted"
)

# =====================================================
# Export CSV
# =====================================================

@router.get("/appointments/export")
def export_appointments(
    db: Session = Depends(get_db)
):
    appointments = db.query(Appointment).all()

    filename = "appointments.csv"

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Name",
            "Phone",
            "Date",
            "Time",
            "Reason",
            "Status"
        ])

        for appointment in appointments:
            writer.writerow([
                appointment.id,
                appointment.full_name,
                appointment.phone,
                appointment.preferred_date,
                appointment.preferred_time,
                appointment.reason,
                appointment.status
            ])

    return FileResponse(
        path=filename,
        filename="appointments.csv",
        media_type="text/csv"
    )