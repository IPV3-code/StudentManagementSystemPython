
from unittest.mock import MagicMock
import pytest
from fastapi import HTTPException
from app.handlers.course_age_eligibility_handler import CourseAgeEligibilityHandler
from app.handlers.student_validation_handler import StudentValidationHandler
from app.schemas.student import StudentRequest


@pytest.fixture
def next_handler():
    return MagicMock(spec=StudentValidationHandler)


@pytest.fixture
def handler(next_handler):
    handler = CourseAgeEligibilityHandler()
    handler.set_next(next_handler)
    return handler


@pytest.mark.parametrize(
    "course, age",
    [
        ("BCA", 17),
        ("MCA", 20),
        ("PhD", 23),
        ("MCA", 25),
        ("mca", 20),
        ("bCa", 17),
        ("MBA", 19)
    ]
)
def test_eligible_student(handler, next_handler, course, age):
    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=age,
        course=course
    )

    handler.handle(request)

    next_handler.handle.assert_called_once_with(request)


@pytest.mark.parametrize(
    "course, age",
    [
        ("BCA", 16),
        ("MCA", 19),
        ("PhD", 22),
        ("mca", 19)
    ]
)
def test_ineligible_student(handler, next_handler, course, age):
    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=age,
        course=course
    )

    with pytest.raises(HTTPException) as exception:
        handler.handle(request)

    assert exception.value.status_code == 422

    next_handler.handle.assert_not_called()
