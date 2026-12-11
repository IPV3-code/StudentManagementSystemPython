from unittest.mock import MagicMock

from app.dependencies import get_student_event_publisher
from app.events.student_event_publisher import StudentEventPublisher
from app.events.student_events import StudentCreatedEvent

from app.notifications.notification_factory import (
    EmailNotificationFactory,
    SMSNotificationFactory
)

from app.notifications.notiication_service import (
    EmailNotificationService,
    SMSNotificationService
)


def test_get_student_event_publisher_email():
    notification_factory = MagicMock(spec=EmailNotificationFactory)
    notification_service = MagicMock(spec=EmailNotificationService)

    notification_factory.create_notification.return_value = (
        notification_service
    )

    publisher = get_student_event_publisher(notification_factory)

    assert isinstance(publisher, StudentEventPublisher)

    notification_factory.create_notification.assert_called_once_with()

    event = StudentCreatedEvent("Rahul")

    publisher.publish(event)

    notification_service.send_notification.assert_called_once_with(
        "New student created: Rahul"
    )


def test_get_student_event_publisher_sms():
    notification_factory = MagicMock(spec=SMSNotificationFactory)
    notification_service = MagicMock(spec=SMSNotificationService)

    notification_factory.create_notification.return_value = (
        notification_service
    )

    publisher = get_student_event_publisher(notification_factory)

    assert isinstance(publisher, StudentEventPublisher)

    notification_factory.create_notification.assert_called_once_with()

    event = StudentCreatedEvent("Rahul")

    publisher.publish(event)

    notification_service.send_notification.assert_called_once_with(
        "New student created: Rahul"
    )
