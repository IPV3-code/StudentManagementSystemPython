
from unittest.mock import MagicMock
import pytest
from fastapi import HTTPException
from app.handlers.duplicate_email_handler import DuplicateEmailHandler
from app.handlers.student_validation_handler import StudentValidationHandler
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentRequest


@pytest.fixture
def repository():
    return MagicMock(spec=StudentRepository)


@pytest.fixture
def next_handler():
    return MagicMock(spec=StudentValidationHandler)


@pytest.fixture
def handler(repository, next_handler):
    handler = DuplicateEmailHandler(repository)
    handler.set_next(next_handler)
    return handler


@pytest.fixture
def request_data():
    return StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )


def test_unique_email(handler, repository, next_handler, request_data):
    repository.get_by_email.return_value = None

    handler.handle(request_data)

    repository.get_by_email.assert_called_once_with(
        request_data.email
    )

    next_handler.handle.assert_called_once_with(request_data)


def test_duplicate_email(handler, repository, next_handler, request_data):
    repository.get_by_email.return_value = {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@example.com",
        "age": 25,
        "course": "MCA"
    }

    with pytest.raises(HTTPException) as exception:
        handler.handle(request_data)

    assert exception.value.status_code == 409

    repository.get_by_email.assert_called_once_with(
        request_data.email
    )

    next_handler.handle.assert_not_called()
