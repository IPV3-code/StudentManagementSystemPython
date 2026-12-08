from app.repositories.student_repository import StudentRepository
from app.repositories.marklogic_student_repository import MarkLogicStudentRepository
from app.repositories.mysql_student_repository import MysqlStudentRepository
from abc import ABC, abstractmethod
from httpx import Client
from sqlalchemy.orm import Session


class DatabaseFactory(ABC):
    @abstractmethod
    def create_student_repository(self) -> StudentRepository:
        pass


class MarkLogicDatabaseFactory(DatabaseFactory):
    def __init__(self, client: Client):
        self.client = client

    def create_student_repository(self) -> StudentRepository:
        return MarkLogicStudentRepository(self.client)


class MysqlDatabaseFactory(DatabaseFactory):
    def __init__(self, session: Session):
        self.session = session

    def create_student_repository(self) -> StudentRepository:
        return MysqlStudentRepository(self.session)
