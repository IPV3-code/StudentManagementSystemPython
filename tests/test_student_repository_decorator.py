from unittest.mock import MagicMock
from app.repositories.student_repository import StudentRepository
from app.decorators.student_repository_decorators import StudentRepositoryDecorator
import pytest
from app.schemas.student import StudentRequest


@pytest.fixture
def sample_student():
    return {"id": 1, "name": "test",
            "email": "test@gmail.com", "age": 21, "course": "MBA"}


@pytest.fixture
def repository():
    return MagicMock(spec=StudentRepository)


@pytest.fixture
def decorator(repository):
    return StudentRepositoryDecorator(repository)


@pytest.fixture
def student_request():
    return StudentRequest(name="test", email="test@gmail.com", age=21, course="MBA")


def test_decorator_get_by_id(sample_student, repository, decorator):

    repository.get_by_id.return_value = sample_student

    result = decorator.get_by_id(1)

    assert decorator.repository is repository
    assert result is sample_student
    repository.get_by_id.assert_called_once_with(1)


def test_decorator_get_by_email(sample_student, repository, decorator):
    repository.get_by_email.return_value = sample_student

    result = decorator.get_by_email("test@gmail.com")

    assert result is sample_student
    assert decorator.repository is repository
    repository.get_by_email.assert_called_once_with("test@gmail.com")


def test_decorator_get_all(sample_student, repository, decorator):
    repository.get_all.return_value = [sample_student]

    result = decorator.get_all("MBA", 10, 0)

    assert result is repository.get_all.return_value
    assert decorator.repository is repository
    repository.get_all.assert_called_once_with("MBA", 10, 0)


def test_decorator_create(student_request, repository, decorator, sample_student):
    repository.create.return_value = sample_student

    result = decorator.create(student_request)

    assert result is sample_student
    assert decorator.repository is repository
    repository.create.assert_called_once_with(student_request)


def test_decorator_update(student_request, repository, decorator, sample_student):
    repository.update.return_value = sample_student

    result = decorator.update(1, student_request)

    assert result is sample_student
    assert decorator.repository is repository
    repository.update.assert_called_once_with(1, student_request)


def test_decorator_patch(repository, decorator, sample_student):
    repository.patch.return_value = sample_student

    result = decorator.patch(1, {"name": "test_updated"})

    assert result is sample_student
    assert decorator.repository is repository
    repository.patch.assert_called_once_with(1, {"name": "test_updated"})


def test_decorator_delete(repository, decorator):
    repository.delete.return_value = True
    result = decorator.delete(1)

    assert result is True
    assert decorator.repository is repository
    repository.delete.assert_called_once_with(1)


def test_decorator_delete_not_found(repository, decorator):
    repository.delete.return_value = False
    result = decorator.delete(9999)

    assert result is False
    assert decorator.repository is repository
    repository.delete.assert_called_once_with(9999)


def test_decorator_exception_propagation(repository, decorator):
    repository.get_by_id.side_effect = RuntimeError("Operation Failed")

    with pytest.raises(RuntimeError):
        decorator.get_by_id(1)

    assert decorator.repository is repository
    repository.get_by_id.assert_called_once_with(1)
