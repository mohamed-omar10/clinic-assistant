from pydantic import BaseModel, Field

class AskRequest(BaseModel):
    question: str = Field(min_length=3)

class Citation(BaseModel):
    document_name: str
    page: int
    section: str
    chunk_index: int

class AskResponse(BaseModel):
    answer: str
    citations: list[Citation]

class AppointmentRequest(BaseModel):
    doctor_name: str
    student_name: str
    student_id: str
    preferred_day: str

class AppointmentResponse(BaseModel):
    appointment_id: str
    doctor_name: str
    student_name: str
    student_id: str
    preferred_day: str
    status: str
