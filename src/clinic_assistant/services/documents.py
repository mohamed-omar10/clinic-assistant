import secrets
from clinic_assistant.core.config import settings
from clinic_assistant.core.errors import ValidationError
from clinic_assistant.services.chunking import chunk_text
from clinic_assistant.services.loaders import load_document

class DocumentStore:
    def __init__(self):
        self.documents = []
        self.chunks = []
    def add(self, filename, data):
        if len(data) > settings.max_upload_bytes:
            raise ValidationError("File is larger than 5 MB.", {"filename": filename})
        text = load_document(filename, data)
        pieces = chunk_text(text)
        if not pieces:
            raise ValidationError("Document contains no readable text.", {"filename": filename})
        doc_id = "DOC-" + secrets.token_hex(4).upper()
        self.documents.append({"document_id": doc_id, "name": filename, "chunks": len(pieces)})
        for i, piece in enumerate(pieces):
            self.chunks.append({"document_name": filename, "page": 1, "section": "", "chunk_index": i, "text": piece})
        return {"document_id": doc_id, "name": filename, "chunks": len(pieces)}
    def list(self):
        return list(self.documents)
