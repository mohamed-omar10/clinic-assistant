from contextlib import asynccontextmanager
from fastapi import FastAPI
from clinic_assistant.api.dependencies import services
from clinic_assistant.api.error_handlers import app_error_handler
from clinic_assistant.api.routes import router
from clinic_assistant.core.errors import AppError
from clinic_assistant.core.logging import log

@asynccontextmanager
async def lifespan(app):
    log.info("clinic_assistant_started", provider=services.provider.name)
    yield

app = FastAPI(title="University Clinic Assistant", version="0.1.0", lifespan=lifespan)
app.add_exception_handler(AppError, app_error_handler)
app.include_router(router)
