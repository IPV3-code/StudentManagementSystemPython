from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentRequest


class StudentRepositoryDecorator(StudentRepository):
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def get_by_id(self, student_id: int):
        return self.repository.get_by_id(student_id)

    def get_by_email(self, email: str):
        return self.repository.get_by_email(email)

    def get_all(self, course: str | None = None, limit: int = 10, offset: int = 0):
        return self.repository.get_all(course, limit, offset)

    def create(self, student_data: StudentRequest):
        return self.repository.create(student_data)

    def update(self, student_id: int, student_data: StudentRequest):
        return self.repository.update(student_id, student_data)

    def patch(self, student_id: int, update_data: dict):
        return self.repository.patch(student_id, update_data)

    def delete(self, student_id: int):
        return self.repository.delete(student_id)
