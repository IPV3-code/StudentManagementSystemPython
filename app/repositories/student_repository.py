from abc import ABC, abstractmethod
from app.schemas.student import StudentRequest


class StudentRepository(ABC):
    @abstractmethod
    def get_by_id(self, student_id: int):
        pass

    @abstractmethod
    def get_by_email(self, email: str):
        pass

    @abstractmethod
    def get_all(self,  course: str | None = None, limit: int = 10, offset: int = 0):
        pass

    @abstractmethod
    def create(self, student_data: StudentRequest):
        pass

    @abstractmethod
    def update(self,  student_id: int, student_data: StudentRequest):
        pass

    @abstractmethod
    def patch(self, student_id: int, update_data: dict):
        pass

    @abstractmethod
    def delete(self, student_id: int):
        pass
