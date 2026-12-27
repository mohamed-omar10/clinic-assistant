class AppError(Exception):
    status_code = 400
    code = "app_error"
    def __init__(self, message, details=None):
        super().__init__(message)
        self.message = message
        self.details = details or {}

class NotFoundError(AppError):
    status_code = 404
    code = "not_found"

class ValidationError(AppError):
    status_code = 422
    code = "validation_error"
