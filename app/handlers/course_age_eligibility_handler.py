from app.handlers.base_student_validation_handler import BaseStudentValidationHandler
from app.schemas.student import StudentRequest
from fastapi import HTTPException, status


class CourseAgeEligibilityHandler(BaseStudentValidationHandler):
    def __init__(self):
        super().__init__()
        self.min_course_age = {"BCA": 17, "MCA": 20, "PHD": 23}

    def handle(self, request: StudentRequest) -> None:
        course = (request.course).upper()
        min_age = self.min_course_age.get(course, None)

        if min_age is not None and request.age < min_age:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail="Student age eligibility not met."
            )

        super().handle(request)
