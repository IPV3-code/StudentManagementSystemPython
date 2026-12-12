from app.notifications.notification_factory import EmailNotificationFactory, NotificationFactory
from app.repositories.student_repository import StudentRepository
from app.factory.database_factory import MysqlDatabaseFactory, MarkLogicDatabaseFactory, DatabaseFactory
from app.database import get_marklogic_client, get_mysql_session
from fastapi import Depends
from httpx import Client
from sqlalchemy.orm import Session
from app.decorators.logging_student_repository import LoggingStudentRepository
import os
from dotenv import load_dotenv
from app.events.student_event_publisher import StudentEventPublisher
from app.observer.notification_observer import NotificationObserver
from app.handlers.duplicate_email_handler import DuplicateEmailHandler
from app.handlers.course_age_eligibility_handler import CourseAgeEligibilityHandler
from app.handlers.student_validation_handler import StudentValidationHandler

load_dotenv()

DATABASE_TYPE = os.getenv("DATABASE_TYPE")


def get_notification_factory() -> NotificationFactory:
    return EmailNotificationFactory()


def get_marklogic_database_factory(client: Client = Depends(get_marklogic_client)) -> DatabaseFactory:
    return MarkLogicDatabaseFactory(client)


def get_mysql_database_factory(session: Session = Depends(get_mysql_session)) -> DatabaseFactory:
    return MysqlDatabaseFactory(session)


if DATABASE_TYPE == "mysql":
    get_database_factory = get_mysql_database_factory
elif DATABASE_TYPE == "marklogic":
    get_database_factory = get_marklogic_database_factory
else:
    raise RuntimeError(f"Invalid Database Type : {DATABASE_TYPE}")


def get_student_repository(database_factory: DatabaseFactory = Depends(get_database_factory)) -> StudentRepository:
    repository = database_factory.create_student_repository()
    return LoggingStudentRepository(repository)


def get_student_event_publisher(notification_factory: NotificationFactory = Depends(get_notification_factory)) -> StudentEventPublisher:
    notification_service = notification_factory.create_notification()
    notification_observer = NotificationObserver(notification_service)
    event_publisher = StudentEventPublisher()
    event_publisher.subscribe(notification_observer)

    return event_publisher


def get_student_validation_handler(repository: StudentRepository = Depends(get_student_repository)) -> StudentValidationHandler:
    email_handler = DuplicateEmailHandler(repository)
    age_eligibility_handler = CourseAgeEligibilityHandler()

    email_handler.set_next(age_eligibility_handler)

    return email_handler
