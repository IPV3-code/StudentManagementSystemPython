from app.observer.student_event_observer import StudentEventObserver
from app.events.student_events import StudentCreatedEvent
import logging

logger = logging.getLogger(__name__)


class StudentEventPublisher:
    def __init__(self):
        self._observers: list[StudentEventObserver] = []

    def subscribe(self, observer: StudentEventObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)
        return None

    def unsubscribe(self, observer: StudentEventObserver) -> None:
        if observer in self._observers:
            self._observers.remove(observer)
        return None

    def publish(self, event: StudentCreatedEvent) -> None:
        for observer in self._observers:
            try:
                observer.update(event)
            except Exception as e:
                logger.error(
                    f'{type(observer).__name__} is failed with {type(e).__name__}')
        return None
