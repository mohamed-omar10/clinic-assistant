import secrets
from clinic_assistant.core.errors import NotFoundError

KNOWN_DOCTORS = ["Dr. Sara Adel", "Dr. Karim Nabil", "Dr. Heba Samir", "Dr. Omar Fathy"]

class AppointmentService:
    def __init__(self):
        self.appointments = {}
    def book(self, doctor_name, student_name, student_id, preferred_day):
        if doctor_name not in KNOWN_DOCTORS:
            raise NotFoundError(
                "This doctor is not in the clinic doctors list.",
                {"doctor_name": doctor_name, "known_doctors": KNOWN_DOCTORS},
            )
        appointment_id = "APT-" + secrets.token_hex(4).upper()
        record = {
            "appointment_id": appointment_id,
            "doctor_name": doctor_name,
            "student_name": student_name,
            "student_id": student_id,
            "preferred_day": preferred_day,
            "status": "booked",
        }
        self.appointments[appointment_id] = record
        return record
    def get(self, appointment_id):
        record = self.appointments.get(appointment_id)
        if record is None:
            raise NotFoundError("Appointment not found.", {"appointment_id": appointment_id})
        return record
