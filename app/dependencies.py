from app.notifications.notification_factory import EmailNotificationFactory, NotificationFactory
from app.repositories.student_repository import StudentRepository
from app.repositories.marklogic_student_repository import MarkLogicStudentRepository
from app.database import get_marklogic_client
from fastapi import Depends
from httpx import Client


def get_notification_factory() -> NotificationFactory:
    return EmailNotificationFactory()


def get_student_repository(client: Client = Depends(get_marklogic_client)) -> StudentRepository:
    return MarkLogicStudentRepository(client)
