from sqlalchemy.orm import Session
from app.repositories.student_repository import StudentRepository
from sqlalchemy import select, inspect
from app.models.mysql_student import Student
from app.schemas.student import StudentRequest


class MysqlStudentRepository(StudentRepository):
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, student_id) -> dict | None:
        student = self.session.get(Student, student_id)
        if student is None:
            return None

        return self._to_dict(student)

    @staticmethod
    def _to_dict(student: Student) -> dict:
        student_data = {}
        names = inspect(student).mapper.column_attrs.keys()
        for name in names:
            student_data[name] = getattr(student, name)

        return student_data

    def get_by_email(self, email: str) -> dict | None:
        stmt = select(Student).where(Student.email == email)
        student = self.session.execute(stmt).scalar_one_or_none()

        if student is None:
            return None

        return self._to_dict(student)

    def get_all(self, course: str = None, limit: int = 10, offset: int = 0) -> list[dict]:
        stmt = select(Student).order_by(
            Student.id.asc()).offset(offset).limit(limit)

        if course is not None:
            stmt = stmt.where(
                Student.course == course)

        students = self.session.execute(stmt).scalars().all()

        students_data = []
        for student in students:
            students_data.append(self._to_dict(student))

        return students_data

    def create(self, student_data: StudentRequest) -> dict:
        student = Student(**student_data.model_dump())
        try:
            self.session.add(student)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise
        self.session.refresh(student)

        return self._to_dict(student)

    @staticmethod
    def _set_attributes(existing_student: Student, student_data: dict) -> None:
        for key, val in student_data.items():
            if key not in ["name", "email", "course", "age"]:
                raise ValueError(f'Invalid Student attribute : {key}')
            setattr(existing_student, key, val)

    def _update_student(self, student_id: int, student_data: dict) -> dict | None:
        existing_student = self.session.get(Student, student_id)

        if existing_student is None:
            return None

        try:
            self._set_attributes(
                existing_student, student_data)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise
        self.session.refresh(existing_student)

        return self._to_dict(existing_student)

    def update(self, student_id: int, student_data: StudentRequest) -> dict | None:
        updated_student = student_data.model_dump()
        return self._update_student(student_id, updated_student)

    def patch(self, student_id: int, update_data: dict) -> dict | None:
        return self._update_student(student_id, update_data)

    def delete(self, student_id: int) -> bool:
        existing_student = self.session.get(Student, student_id)

        if existing_student is None:
            return False

        try:
            self.session.delete(existing_student)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

        return True
