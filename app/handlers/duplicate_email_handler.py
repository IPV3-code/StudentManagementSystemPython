from app.handlers.base_student_validation_handler import BaseStudentValidationHandler
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentRequest
from fastapi import HTTPException, status


class DuplicateEmailHandler(BaseStudentValidationHandler):
    def __init__(self, repository: StudentRepository):
        super().__init__()
        self.repository = repository

    def handle(self, request: StudentRequest) -> None:
        existing_student = self.repository.get_by_email(request.email)

        if existing_student:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Student with this email id already exists."
            )

        super().handle(request)
