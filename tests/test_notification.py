from httpx import Client
from unittest.mock import MagicMock
from app.notifications.notification_factory import EmailNotificationFactory, SMSNotificationFactory
from app.controllers.student_controller import get_student_service
from app.services.student_service import StudentService
from app.notifications.notiication_service import EmailNotificationService, SMSNotificationService


def test_get_student_service_email():
    mock_client = MagicMock(spec=Client)
    notification_factory = EmailNotificationFactory()
    student_service = get_student_service(mock_client, notification_factory)
    assert isinstance(student_service, StudentService)
    assert isinstance(student_service.notification_service,
                      EmailNotificationService)


def test_get_student_service_sms():
    mock_client = MagicMock(spec=Client)
    notification_factory = SMSNotificationFactory()
    student_service = get_student_service(mock_client, notification_factory)
    assert isinstance(student_service, StudentService)
    assert isinstance(student_service.notification_service,
                      SMSNotificationService)
