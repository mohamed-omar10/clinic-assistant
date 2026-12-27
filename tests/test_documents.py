import pytest
from clinic_assistant.core.errors import ValidationError
from clinic_assistant.services.chunking import chunk_text
from clinic_assistant.services.documents import DocumentStore
from clinic_assistant.services.loaders import load_document

def test_chunking_overlap():
    chunks = chunk_text("word " * 400)
    assert len(chunks) > 1

def test_chunking_empty():
    assert chunk_text("   ") == []

def test_load_txt():
    assert "clinic" in load_document("a.txt", b"clinic hours")

def test_load_rejects_exe():
    with pytest.raises(ValidationError):
        load_document("a.exe", b"MZ")

def test_load_rejects_fake_pdf():
    with pytest.raises(ValidationError):
        load_document("a.pdf", b"not a pdf")

def test_store_add_and_list():
    store = DocumentStore()
    result = store.add("hours.txt", b"The clinic opens at 8 AM on weekdays.")
    assert result["chunks"] == 1
    assert store.list()[0]["name"] == "hours.txt"

def test_store_rejects_empty():
    store = DocumentStore()
    with pytest.raises(ValidationError):
        store.add("empty.txt", b"   ")

def test_upload_bad_extension_via_api(client):
    r = client.post("/documents", files={"file": ("x.exe", b"MZ", "application/octet-stream")})
    assert r.status_code == 422
    assert r.json()["error"]["code"] == "validation_error"

def test_upload_markdown_via_api(client):
    r = client.post("/documents", files={"file": ("doctors.md", b"# Doctors\nDr. Sara Adel general medicine.", "text/markdown")})
    assert r.status_code == 201
    assert r.json()["chunks"] >= 1
