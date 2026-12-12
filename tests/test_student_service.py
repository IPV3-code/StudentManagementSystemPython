from unittest.mock import MagicMock

import pytest
from fastapi import HTTPException

from app.services.student_service import StudentService
from app.notifications.notiication_service import EmailNotificationService
from app.schemas.student import StudentRequest, StudentPatchRequest

from app.events.student_event_publisher import StudentEventPublisher
from app.events.student_events import StudentCreatedEvent
from app.handlers.student_validation_handler import StudentValidationHandler


@pytest.fixture
def mock_client():
    return MagicMock()


@pytest.fixture
def mock_event_publisher():
    return MagicMock(spec=StudentEventPublisher)


@pytest.fixture
def mock_validation_handler():
    return MagicMock(spec=StudentValidationHandler)


@pytest.fixture
def service(mock_client, mock_event_publisher, mock_validation_handler):
    return StudentService(mock_client, mock_event_publisher, mock_validation_handler)


@pytest.fixture
def sample_student():
    return {
        "id": 1,
        "name": "Rahul",
        "email": "rahul@example.com",
        "age": 25,
        "course": "MCA"
    }


def test_get_all_students(service, sample_student):
    service.repository.get_all = MagicMock(
        return_value=[sample_student]
    )

    result = service.get_all_students()

    assert len(result) == 1
    assert result[0].name == "Rahul"
    assert result[0].id == 1

    service.repository.get_all.assert_called_once_with(
        None, 10, 0
    )


def test_get_all_students_with_filters(service, sample_student):
    service.repository.get_all = MagicMock(
        return_value=[sample_student]
    )

    result = service.get_all_students(
        course="MCA",
        limit=5,
        offset=10
    )

    assert len(result) == 1

    service.repository.get_all.assert_called_once_with(
        "MCA", 5, 10
    )


def test_get_student_by_id(service, sample_student):
    service.repository.get_by_id = MagicMock(
        return_value=sample_student
    )

    result = service.get_student_by_id(1)

    assert result.id == 1
    assert result.name == "Rahul"
    assert result.email == "rahul@example.com"

    service.repository.get_by_id.assert_called_once_with(1)


def test_get_student_by_id_not_found(service):
    service.repository.get_by_id = MagicMock(
        return_value=None
    )

    with pytest.raises(HTTPException) as exception:
        service.get_student_by_id(999)

    assert exception.value.status_code == 404


def test_create_student(service, sample_student):
    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )

    student_event = StudentCreatedEvent(sample_student['name'])

    service.repository.create = MagicMock(
        return_value=sample_student
    )

    result = service.create_student(request)

    assert result.id == 1
    assert result.name == "Rahul"

    service.validation_handler.handle.assert_called_once_with(
        request)

    service.repository.create.assert_called_once_with(request)
    service.event_publisher.publish.assert_called_once_with(student_event)


def test_create_student_duplicate_email(service, sample_student):
    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=25,
        course="MCA"
    )

    service.validation_handler.handle.side_effect = HTTPException(
        status_code=409,
        detail="Student with this email id already exists."
    )

    service.repository.create = MagicMock()

    with pytest.raises(HTTPException) as exception:
        service.create_student(request)

    assert exception.value.status_code == 409

    service.repository.create.assert_not_called()
    service.event_publisher.publish.assert_not_called()


def test_update_student(service, sample_student):
    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=26,
        course="MCA"
    )

    updated_student = {
        **sample_student,
        "age": 26
    }

    service.repository.update = MagicMock(
        return_value=updated_student
    )

    result = service.update_student(1, request)

    assert result.id == 1
    assert result.age == 26

    service.repository.update.assert_called_once_with(
        1, request
    )


def test_update_student_not_found(service):
    request = StudentRequest(
        name="Rahul",
        email="rahul@example.com",
        age=26,
        course="MCA"
    )

    service.repository.update = MagicMock(
        return_value=None
    )

    with pytest.raises(HTTPException) as exception:
        service.update_student(999, request)

    assert exception.value.status_code == 404


def test_patch_student(service, sample_student):
    patch_request = StudentPatchRequest(age=26)

    updated_student = {
        **sample_student,
        "age": 26
    }

    service.repository.patch = MagicMock(
        return_value=updated_student
    )

    result = service.patch_student(1, patch_request)

    assert result.id == 1
    assert result.age == 26

    service.repository.patch.assert_called_once_with(
        1, {"age": 26}
    )


def test_patch_student_not_found(service):
    patch_request = StudentPatchRequest(age=26)

    service.repository.patch = MagicMock(
        return_value=None
    )

    with pytest.raises(HTTPException) as exception:
        service.patch_student(999, patch_request)

    assert exception.value.status_code == 404


def test_delete_student(service):
    service.repository.delete = MagicMock(
        return_value=True
    )

    result = service.delete_student(1)

    assert result == {
        "message": "Student deleted successfully"
    }

    service.repository.delete.assert_called_once_with(1)


def test_delete_student_not_found(service):
    service.repository.delete = MagicMock(
        return_value=False
    )

    with pytest.raises(HTTPException) as exception:
        service.delete_student(999)

    assert exception.value.status_code == 404

    service.repository.delete.assert_called_once_with(999)
