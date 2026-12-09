from unittest.mock import MagicMock
from app.decorators.logging_student_repository import LoggingStudentRepository
from app.repositories.student_repository import StudentRepository
import pytest
import logging
from app.schemas.student import StudentRequest


@pytest.fixture
def repository():
    return MagicMock(spec=StudentRepository)


@pytest.fixture
def logger_repository(repository):
    return LoggingStudentRepository(repository)


def test_logging_student_repository(caplog, repository, logger_repository):
    caplog.set_level(logging.INFO)
    student = {
        "id": 1, "name": "test", "email": "test@gmail.com", "age": 21, "course": "MBA"}
    repository.get_by_id.return_value = student

    result = logger_repository.get_by_id(1)

    assert result is student
    repository.get_by_id.assert_called_once_with(1)
    assert "get_by_id started" in caplog.text
    assert "get_by_id completed in" in caplog.text


def test_failed_operation_logging(caplog, repository, logger_repository):
    caplog.set_level(logging.INFO)
    repository.get_by_id.side_effect = RuntimeError('Operation Failed')

    with pytest.raises(RuntimeError, match="Operation Failed"):
        logger_repository.get_by_id(1)

    repository.get_by_id.assert_called_once_with(1)
    assert "get_by_id started" in caplog.text
    assert "get_by_id failed after" in caplog.text
    assert "RuntimeError" in caplog.text
    assert "get_by_id completed" not in caplog.text


@pytest.mark.parametrize("method_name, args, expected", [('get_by_id', (1,), {"id": 1, "name": "test", "email": "test@gmail.com", "age": 21, "course": "MBA"}),
                                                         ('delete', (1,), True),
                                                         ('get_all', ('MBA', 10, 0), [{
                                                          "id": 1, "name": "test", "email": "test@gmail.com", "age": 21, "course": "MBA"}]),
                                                         ('get_by_email', ('test@gmail.com',), {
                                                          "id": 1, "name": "test", "email": "test@gmail.com", "age": 21, "course": "MBA"}),
                                                         ('create', (StudentRequest(name="test", email="test@gmail.com", age=21, course="MBA"),), {
                                                          "id": 1, "name": "test", "email": "test@gmail.com", "age": 21, "course": "MBA"}),
                                                         ('patch', (1, {"name": "test_updated"}, ), {
                                                          "id": 1, "name": "test_updated", "email": "test@gmail.com", "age": 21, "course": "MBA"}),
                                                         ('update', (1, StudentRequest(
                                                             name="test_updated", email="test_updated@gmail.com", age=22, course="MBBS")), {
                                                          "id": 1, "name": "test_updated", "email": "test_updated@gmail.com", "age": 22, "course": "MBBS"})
                                                         ])
def test_all_logging(caplog, repository, logger_repository, method_name, args, expected):
    caplog.set_level(logging.INFO)
    method = getattr(repository, method_name)
    method.return_value = expected

    method_call = getattr(logger_repository, method_name)
    result = method_call(*args)

    assert result is expected
    method.assert_called_once_with(*args)
    assert f"{method_name} started" in caplog.text
    assert f"{method_name} completed" in caplog.text
