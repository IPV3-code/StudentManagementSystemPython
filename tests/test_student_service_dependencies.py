from unittest.mock import MagicMock
from app.controllers.student_controller import get_student_service
from app.services.student_service import StudentService
from app.repositories.student_repository import StudentRepository
from app.events.student_event_publisher import StudentEventPublisher
from app.handlers.student_validation_handler import StudentValidationHandler


def test_get_student_service():
    student_repository = MagicMock(spec=StudentRepository)
    event_publisher = MagicMock(spec=StudentEventPublisher)
    validation_handler = MagicMock(spec=StudentValidationHandler)

    student_service = get_student_service(
        student_repository,
        event_publisher,
        validation_handler
    )

    assert isinstance(student_service, StudentService)
    assert student_service.repository is student_repository
    assert student_service.event_publisher is event_publisher
    assert student_service.validation_handler is validation_handler
