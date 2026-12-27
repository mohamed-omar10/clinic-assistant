# API Contract

All errors use one shape:
`{"error": {"code": "...", "message": "...", "details": {...}}}`

| Method | Path | Purpose |
|---|---|---|
| GET | /health | status + active provider |
| GET | /documents | list uploaded documents |
| POST | /documents | upload txt/md/pdf (max 5 MB) |
| POST | /ask | cited answer from uploaded documents |
| POST | /appointments | book with a known doctor, returns appointment id |
| GET | /appointments/{appointment_id} | fetch an appointment |
