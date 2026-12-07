from unittest.mock import MagicMock
from app.repositories.marklogic_student_repository import MarkLogicStudentRepository
from app.repositories.mysql_student_repository import MysqlStudentRepository
from app.dependencies import get_student_marklogic_repository, get_student_mysql_repository
from httpx import Client
from sqlalchemy.orm import Session


def test_get_student_marklogic_repository():
    client = MagicMock(spec=Client)
    repository = get_student_marklogic_repository(client)
    assert isinstance(repository, MarkLogicStudentRepository)
    assert repository.client is client


def test_get_student_mysql_repository():
    session = MagicMock(spec=Session)
    repository = get_student_mysql_repository(session)
    assert isinstance(repository, MysqlStudentRepository)
    assert repository.session is session
