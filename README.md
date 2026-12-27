# University Clinic Assistant 🏥

**Mohamed Omar Abdelraouf — محمد عمر عبدالرؤوف — Code: 231229**

A solo AI Engineering project: students ask questions about the university
clinic (working hours, services, insurance coverage, required documents) and
get answers **grounded in uploaded clinic documents, with citations** — and
they can **book a clinic appointment** and receive a real appointment id.

> **No API key? No problem.** The project runs and its tests pass **without
> any OpenAI API key**. By default it uses a built-in mock (fake) LLM
> provider that answers extractively from the retrieved document chunks,
> fully offline and free. Adding a real key later is optional and switches
> the provider automatically.

Built session by session (see `docs/`):

- **Session 1** — first LLM call from Python (`scripts/session1_llm_call.py`),
  key in `.env`, `.env` in `.gitignore` before the first commit, four domain
  attempts and where they fail (`docs/session1-attempts.md`).
- **Session 2** — RFC (`docs/RFC.md`), layered structure
  (`core / providers / services / prompts / api`, one-way dependencies),
  pydantic-settings validated at startup, structlog logging, one provider
  interface, one timeout.
- **Session 3** — API contract (`docs/contract.md`), FastAPI `/health` +
  core endpoints, pydantic schemas, errors raised in services and converted
  to one unified HTTP error shape in one file, services built once in the
  lifespan and injected with `Depends`.
- **Session 4** — secure `POST /documents` (txt/md/pdf allowlist, random
  disk name, size limit, magic-byte sniffing), loader per format preserving
  page/section, text cleaning, chunks of 800 chars with 120 overlap.

## Run it

You need [uv](https://docs.astral.sh/uv/) installed. Then:

```bash
uv sync
uv run fastapi dev src/clinic_assistant/main.py
```

Open http://127.0.0.1:8000/docs and try the endpoints, or from a terminal:

```bash
curl http://127.0.0.1:8000/health

# 1) Upload the sample documents
curl -F "file=@sample_documents/clinic-hours.txt" http://127.0.0.1:8000/documents
curl -F "file=@sample_documents/services-and-insurance.txt" http://127.0.0.1:8000/documents
curl -F "file=@sample_documents/doctors.md" http://127.0.0.1:8000/documents

# 2) Ask a question (answer comes from the documents, with citations)
curl -X POST http://127.0.0.1:8000/ask -H "Content-Type: application/json" \
  -d '{"question": "What are the clinic working hours on Saturday?"}'

# 3) Book an appointment and fetch it by its id
curl -X POST http://127.0.0.1:8000/appointments -H "Content-Type: application/json" \
  -d '{"doctor_name": "Dr. Sara Adel", "student_name": "Mohamed", "student_id": "20240123", "preferred_day": "Monday"}'
curl http://127.0.0.1:8000/appointments/APT-XXXXXXXX
```

Run the tests (also offline, no key needed):

```bash
uv run pytest
```

## Optional: use the real OpenAI provider later

Copy `.env.example` to `.env`, put a real `OPENAI_API_KEY` in it, and restart.
The `.env` file is git-ignored and must never be committed.
