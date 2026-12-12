
from unittest.mock import MagicMock
from app.handlers.student_validation_handler import StudentValidationHandler
from app.handlers.base_student_validation_handler import BaseStudentValidationHandler
from app.schemas.student import StudentRequest


def test_set_next():
    handler = BaseStudentValidationHandler()
    next_handler = MagicMock(spec=StudentValidationHandler)

    result = handler.set_next(next_handler)

    assert result is next_handler


def test_handle_with_next_handler():
    handler = BaseStudentValidationHandler()
    next_handler = MagicMock(spec=StudentValidationHandler)

    handler.set_next(next_handler)

    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )

    handler.handle(request)

    next_handler.handle.assert_called_once_with(request)


def test_handle_without_next_handler():
    handler = BaseStudentValidationHandler()

    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )

    assert handler.handle(request) is None
