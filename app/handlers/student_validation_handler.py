from abc import ABC, abstractmethod
from app.schemas.student import StudentRequest


class StudentValidationHandler(ABC):
    @abstractmethod
    def set_next(self, next_handler: "StudentValidationHandler") -> "StudentValidationHandler":
        pass

    @abstractmethod
    def handle(self, request: StudentRequest) -> None:
        pass
