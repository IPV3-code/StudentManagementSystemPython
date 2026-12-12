
from unittest.mock import MagicMock
import pytest
from fastapi import HTTPException
from app.dependencies import get_student_validation_handler
from app.handlers.duplicate_email_handler import DuplicateEmailHandler
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentRequest


@pytest.fixture
def repository():
    return MagicMock(spec=StudentRepository)


@pytest.fixture
def handler(repository):
    return get_student_validation_handler(repository)


def test_get_student_validation_handler(handler):
    assert isinstance(handler, DuplicateEmailHandler)


def test_validation_chain_success(handler, repository):
    repository.get_by_email.return_value = None

    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )

    assert handler.handle(request) is None

    repository.get_by_email.assert_called_once_with(
        request.email
    )


def test_validation_chain_duplicate_email(handler, repository):
    repository.get_by_email.return_value = {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@example.com",
        "age": 25,
        "course": "MCA"
    }

    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )

    with pytest.raises(HTTPException) as exception:
        handler.handle(request)

    assert exception.value.status_code == 409


def test_validation_chain_age_eligibility(handler, repository):
    repository.get_by_email.return_value = None

    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=19,
        course="MCA"
    )

    with pytest.raises(HTTPException) as exception:
        handler.handle(request)

    assert exception.value.status_code == 422

    repository.get_by_email.assert_called_once_with(
        request.email
    )


def test_validation_chain_stops_on_first_failure(handler, repository):
    repository.get_by_email.return_value = {
        "id": 1,
        "email": "rahul@example.com"
    }

    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=19,
        course="MCA"
    )

    with pytest.raises(HTTPException) as exception:
        handler.handle(request)

    assert exception.value.status_code == 409
