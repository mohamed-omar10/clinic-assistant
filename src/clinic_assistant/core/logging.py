import structlog
structlog.configure(processors=[structlog.processors.add_log_level, structlog.dev.ConsoleRenderer()])
log = structlog.get_logger("clinic_assistant")
