from unittest.mock import MagicMock
from app.notifications.notification_factory import EmailNotificationFactory, SMSNotificationFactory
from app.controllers.student_controller import get_student_service
from app.services.student_service import StudentService
from app.notifications.notiication_service import EmailNotificationService, SMSNotificationService
from app.repositories.student_repository import StudentRepository


def test_get_student_service_email():
    student_repository = MagicMock(spec=StudentRepository)
    notification_factory = EmailNotificationFactory()
    student_service = get_student_service(
        student_repository, notification_factory)
    assert isinstance(student_service, StudentService)
    assert isinstance(student_service.notification_service,
                      EmailNotificationService)
    assert student_service.repository is student_repository


def test_get_student_service_sms():
    student_repository = MagicMock(spec=StudentRepository)
    notification_factory = SMSNotificationFactory()
    student_service = get_student_service(
        student_repository, notification_factory)
    assert isinstance(student_service, StudentService)
    assert isinstance(student_service.notification_service,
                      SMSNotificationService)
    assert student_service.repository is student_repository
