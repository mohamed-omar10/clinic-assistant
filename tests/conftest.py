import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import pytest
from fastapi.testclient import TestClient
from clinic_assistant.api.dependencies import services
from clinic_assistant.main import app

@pytest.fixture()
def client():
    services.store.documents.clear()
    services.store.chunks.clear()
    services.appointments.appointments.clear()
    return TestClient(app)
