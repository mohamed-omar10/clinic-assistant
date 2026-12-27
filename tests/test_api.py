def upload(client, name, text):
    return client.post("/documents", files={"file": (name, text.encode(), "text/plain")})

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert r.json()["provider"] == "mock"

def test_ask_without_documents_refuses(client):
    r = client.post("/ask", json={"question": "What are the clinic hours on Saturday?"})
    assert r.status_code == 200
    assert r.json()["citations"] == []

def test_upload_and_ask_with_citation(client):
    upload(client, "clinic-hours.txt", "On Saturday the clinic is open from 9:00 AM to 1:00 PM for urgent cases.")
    r = client.post("/ask", json={"question": "What are the clinic hours on Saturday?"})
    assert r.status_code == 200
    assert "9:00" in r.json()["answer"]
    assert r.json()["citations"][0]["document_name"] == "clinic-hours.txt"

def test_list_documents(client):
    upload(client, "a.txt", "Clinic opens at 8 AM every weekday morning.")
    r = client.get("/documents")
    assert r.status_code == 200
    assert len(r.json()) == 1

def test_book_appointment_and_fetch(client):
    r = client.post("/appointments", json={"doctor_name": "Dr. Sara Adel", "student_name": "Mohamed", "student_id": "123", "preferred_day": "Monday"})
    assert r.status_code == 201
    appointment_id = r.json()["appointment_id"]
    assert appointment_id.startswith("APT-")
    r2 = client.get(f"/appointments/{appointment_id}")
    assert r2.status_code == 200
    assert r2.json()["doctor_name"] == "Dr. Sara Adel"

def test_book_unknown_doctor_404(client):
    r = client.post("/appointments", json={"doctor_name": "Dr. Nobody", "student_name": "Mohamed", "student_id": "123", "preferred_day": "Monday"})
    assert r.status_code == 404
    assert r.json()["error"]["code"] == "not_found"
    assert "Dr. Sara Adel" in r.json()["error"]["details"]["known_doctors"]

def test_get_missing_appointment_404(client):
    r = client.get("/appointments/APT-XXXX")
    assert r.status_code == 404

def test_ask_validation_error(client):
    r = client.post("/ask", json={"question": "hi"})
    assert r.status_code == 422
