from fastapi import APIRouter, Depends, File, UploadFile
from clinic_assistant.api.dependencies import get_services
from clinic_assistant.api.schemas import AppointmentRequest, AppointmentResponse, AskRequest, AskResponse

router = APIRouter()

@router.get("/health")
def health(services=Depends(get_services)):
    return {"status": "ok", "provider": services.provider.name}

@router.get("/documents")
def list_documents(services=Depends(get_services)):
    return services.store.list()

@router.post("/documents", status_code=201)
async def upload_document(file: UploadFile = File(...), services=Depends(get_services)):
    data = await file.read()
    return services.store.add(file.filename, data)

@router.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest, services=Depends(get_services)):
    return services.ask.ask(payload.question)

@router.post("/appointments", response_model=AppointmentResponse, status_code=201)
def book_appointment(payload: AppointmentRequest, services=Depends(get_services)):
    return services.appointments.book(payload.doctor_name, payload.student_name, payload.student_id, payload.preferred_day)

@router.get("/appointments/{appointment_id}", response_model=AppointmentResponse)
def get_appointment(appointment_id: str, services=Depends(get_services)):
    return services.appointments.get(appointment_id)
