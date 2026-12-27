import io
from clinic_assistant.core.errors import ValidationError

ALLOWED = {".txt", ".md", ".pdf"}

def load_document(filename, data):
    lower = filename.lower()
    ext = "." + lower.rsplit(".", 1)[-1] if "." in lower else ""
    if ext not in ALLOWED:
        raise ValidationError("Only .txt, .md and .pdf files are allowed.", {"filename": filename})
    if ext == ".pdf":
        if not data.startswith(b"%PDF"):
            raise ValidationError("File does not look like a real PDF.", {"filename": filename})
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(data))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise ValidationError("Text file must be UTF-8 encoded.", {"filename": filename})
