# RFC — University Clinic Assistant

## Problem
Students do not know clinic hours, services, insurance rules, or which
documents to bring, and booking an appointment means queuing at reception.

## Solution
Upload clinic documents once; students ask questions and get cited answers
from those documents only, and book appointments that return a real id.

## Architecture
`api -> services -> providers/core`, one-way dependencies. FastAPI app,
pydantic-settings config validated at startup, structlog logging, one LLM
provider interface (mock by default, OpenAI when a key is present), one
timeout for provider calls.

## Safety
No diagnosis, no treatment advice. Unknown questions get a refusal that
points the student to the clinic reception.
