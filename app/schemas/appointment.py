from pydantic import BaseModel, Field


class AppointmentCreate(BaseModel):

    full_name: str = Field(min_length=2, max_length=100)

    phone: str = Field(min_length=10, max_length=20)

    preferred_date: str

    preferred_time: str

    reason: str


class AppointmentResponse(BaseModel):

    id: int

    full_name: str

    phone: str

    preferred_date: str

    preferred_time: str

    reason: str

    status: str

    class Config:
        from_attributes = True