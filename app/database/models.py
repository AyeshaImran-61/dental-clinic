from sqlalchemy import Column, Integer, String

from app.database.database import Base


class Appointment(Base):

    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String, nullable=False)

    phone = Column(String, nullable=False)

    preferred_date = Column(String, nullable=False)

    preferred_time = Column(String, nullable=False)

    reason = Column(String)

    status = Column(String, default="Pending")