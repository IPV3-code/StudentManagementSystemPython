from unittest.mock import MagicMock
from app.notifications.notification_factory import EmailNotificationFactory, SMSNotificationFactory
from app.controllers.student_controller import get_student_service
from app.services.student_service import StudentService
from app.notifications.notiication_service import EmailNotificationService, SMSNotificationService
from app.repositories.student_repository import StudentRepository
from app.events.student_event_publisher import StudentEventPublisher


def test_get_student_service():
    student_repository = MagicMock(spec=StudentRepository)
    event_publisher = MagicMock(spec=StudentEventPublisher)
    student_service = get_student_service(
        student_repository, event_publisher)
    assert isinstance(student_service, StudentService)
    assert event_publisher is student_service.event_publisher
    assert student_service.repository is student_repository


def test_get_student_service_sms():
    student_repository = MagicMock(spec=StudentRepository)
    event_publisher = MagicMock(spec=StudentEventPublisher)
    student_service = get_student_service(
        student_repository, event_publisher)
    assert isinstance(student_service, StudentService)
    assert event_publisher is student_service.event_publisher
    assert student_service.repository is student_repository
