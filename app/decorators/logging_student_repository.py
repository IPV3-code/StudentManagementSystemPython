from app.decorators.student_repository_decorators import StudentRepositoryDecorator
import logging
import time
from app.schemas.student import StudentRequest

logger = logging.getLogger(__name__)


class LoggingStudentRepository(StudentRepositoryDecorator):

    def _execute_with_logging(self, operation, *args, **kwargs):
        logger.info(
            f'{type(self.repository).__name__} - {operation.__name__} started')
        start_time = time.perf_counter()
        try:
            result = operation(*args, **kwargs)
            end_time = time.perf_counter()
            elapsed_time = (end_time - start_time) * 1000
            logger.info(
                f'{type(self.repository).__name__} - {operation.__name__} completed in {elapsed_time:.2f} ms')
        except Exception as e:
            end_time = time.perf_counter()
            elapsed_time = (end_time - start_time) * 1000
            logger.error(
                f'{type(self.repository).__name__} - {operation.__name__} failed after {elapsed_time:.2f} ms - {type(e).__name__}')
            raise

        return result

    def get_by_id(self, student_id: int):
        result = self._execute_with_logging(super().get_by_id, student_id)
        return result

    def get_by_email(self, email: str):
        result = self._execute_with_logging(super().get_by_email, email)
        return result

    def get_all(self, course: str | None = None, limit: int = 10, offset: int = 0):
        result = self._execute_with_logging(
            super().get_all, course, limit, offset)
        return result

    def create(self, student_data: StudentRequest):
        result = self._execute_with_logging(super().create, student_data)
        return result

    def update(self, student_id: int, student_data: StudentRequest):
        result = self._execute_with_logging(
            super().update, student_id, student_data)
        return result

    def patch(self, student_id: int, update_data: dict):
        result = self._execute_with_logging(
            super().patch, student_id, update_data)
        return result

    def delete(self, student_id: int):
        result = self._execute_with_logging(super().delete, student_id)
        return result
