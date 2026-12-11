from unittest.mock import MagicMock

from app.observer.notification_observer import NotificationObserver
from app.notifications.notiication_service import NotificationService
from app.events.student_events import StudentCreatedEvent


def test_update():
    notification_service = MagicMock(spec=NotificationService)

    observer = NotificationObserver(notification_service)

    event = StudentCreatedEvent("Rahul")

    observer.update(event)

    notification_service.send_notification.assert_called_once_with(
        "New student created: Rahul"
    )
