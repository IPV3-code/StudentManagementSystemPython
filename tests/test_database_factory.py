from unittest.mock import MagicMock
from app.factory.database_factory import MarkLogicDatabaseFactory, MysqlDatabaseFactory
from app.repositories.marklogic_student_repository import MarkLogicStudentRepository
from app.repositories.mysql_student_repository import MysqlStudentRepository
from httpx import Client
from sqlalchemy.orm import Session


def test_marklogic_database_factory():
    client = MagicMock(spec=Client)
    marklogic_factory = MarkLogicDatabaseFactory(client)
    marklogic_repository = marklogic_factory.create_student_repository()

    assert isinstance(marklogic_repository, MarkLogicStudentRepository)
    assert marklogic_repository.client is client


def test_mysql_factory():
    session = MagicMock(spec=Session)
    mysql_factory = MysqlDatabaseFactory(session)
    mysql_repository = mysql_factory.create_student_repository()

    assert isinstance(mysql_repository, MysqlStudentRepository)
    assert mysql_repository.session is session
