from clinic_assistant.core.config import settings
from clinic_assistant.providers.mock_provider import MockProvider
from clinic_assistant.providers.openai_provider import OpenAIProvider
from clinic_assistant.services.appointments import AppointmentService
from clinic_assistant.services.ask import AskService
from clinic_assistant.services.documents import DocumentStore

class Services:
    def __init__(self):
        self.store = DocumentStore()
        self.provider = OpenAIProvider() if settings.openai_api_key else MockProvider()
        self.ask = AskService(self.store, self.provider)
        self.appointments = AppointmentService()

services = Services()

def get_services():
    return services
