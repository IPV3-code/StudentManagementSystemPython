from unittest.mock import MagicMock
from app.factory.database_factory import MarkLogicDatabaseFactory, MysqlDatabaseFactory, DatabaseFactory
from app.repositories.student_repository import StudentRepository
from app.decorators.logging_student_repository import LoggingStudentRepository
from app.dependencies import get_marklogic_database_factory, get_mysql_database_factory, get_student_repository
from httpx import Client
from sqlalchemy.orm import Session


def test_get_marklogic_database_factory():
    client = MagicMock(spec=Client)
    marklogic_factory = get_marklogic_database_factory(client)
    assert isinstance(marklogic_factory, MarkLogicDatabaseFactory)
    assert marklogic_factory.client is client


def test_get_mysql_database_factory():
    session = MagicMock(spec=Session)
    mysql_factory = get_mysql_database_factory(session)
    assert isinstance(mysql_factory, MysqlDatabaseFactory)
    assert mysql_factory.session is session


def test_get_student_repository():
    database_factory = MagicMock(spec=DatabaseFactory)
    student_repository = MagicMock(spec=StudentRepository)

    database_factory.create_student_repository.return_value = student_repository

    repository = get_student_repository(database_factory)

    assert isinstance(repository, LoggingStudentRepository)
    assert repository.repository is student_repository
    database_factory.create_student_repository.assert_called_once()
