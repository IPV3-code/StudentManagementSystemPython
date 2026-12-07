from unittest.mock import MagicMock
from app.repositories.mysql_student_repository import MysqlStudentRepository
import pytest
from sqlalchemy.orm import Session
from app.models.mysql_student import Student
from app.schemas.student import StudentRequest


@pytest.fixture
def sample_student():
    return Student(
        id=1, name="test", email="test@gmail.com", age=21, course="MBA")


@pytest.fixture
def student_request():
    return StudentRequest(name="test", email="test@gmail.com", age=21, course="MBA")


@pytest.fixture
def mock_session():
    return MagicMock(spec=Session)


@pytest.fixture
def repository(mock_session):
    return MysqlStudentRepository(mock_session)


def test_get_by_id(mock_session, repository, sample_student):
    mock_session.get.return_value = sample_student

    student = repository.get_by_id(1)

    assert student['id'] == 1
    assert student['name'] == "test"
    assert student['email'] == "test@gmail.com"
    assert student['course'] == "MBA"
    assert student['age'] == 21

    mock_session.get.assert_called_once_with(Student, 1)


def test_get_by_id_not_found(mock_session, repository):
    mock_session.get.return_value = None

    student = repository.get_by_id(1)

    assert student is None
    mock_session.get.assert_called_once_with(Student, 1)


def test_create_student(mock_session, repository, student_request):
    student = repository.create(student_request)

    assert student['name'] == 'test'
    assert student['email'] == "test@gmail.com"
    assert student['course'] == "MBA"
    assert student['age'] == 21

    mock_session.add.assert_called_once()
    added_student = mock_session.add.call_args.args[0]
    assert isinstance(added_student, Student)

    mock_session.commit.assert_called_once()

    mock_session.refresh.assert_called_once_with(added_student)

    mock_session.rollback.assert_not_called()


def test_create_student_rollback(mock_session, repository, student_request):

    mock_session.commit.side_effect = RuntimeError("Operation Failed")

    with pytest.raises(RuntimeError):
        repository.create(student_request)

    mock_session.add.assert_called_once()
    added_student = mock_session.add.call_args.args[0]
    assert isinstance(added_student, Student)

    mock_session.commit.assert_called_once()

    mock_session.rollback.assert_called_once()

    mock_session.refresh.assert_not_called()
