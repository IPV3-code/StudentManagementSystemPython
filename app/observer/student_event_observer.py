from abc import ABC, abstractmethod
from app.events.student_events import StudentCreatedEvent


class StudentEventObserver(ABC):
    @abstractmethod
    def update(self, event: StudentCreatedEvent) -> None:
        pass
