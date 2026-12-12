from app.handlers.student_validation_handler import StudentValidationHandler
from app.schemas.student import StudentRequest


class BaseStudentValidationHandler(StudentValidationHandler):
    def __init__(self):
        self._next_handler: StudentValidationHandler | None = None

    def set_next(self, next_handler: StudentValidationHandler) -> StudentValidationHandler:
        self._next_handler = next_handler
        return self._next_handler

    def handle(self, request: StudentRequest) -> None:
        if self._next_handler is not None:
            self._next_handler.handle(request)
        else:
            return None
