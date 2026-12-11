from app.observer.student_event_observer import StudentEventObserver
from app.notifications.notiication_service import NotificationService
from app.events.student_events import StudentCreatedEvent


class NotificationObserver(StudentEventObserver):
    def __init__(self, notification_service: NotificationService):
        self.notification_service = notification_service

    def update(self, event: StudentCreatedEvent) -> None:
        self.notification_service.send_notification(
            f'New student created: {event.student_name}')
