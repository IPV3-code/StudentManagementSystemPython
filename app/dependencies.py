from app.notifications.notification_factory import EmailNotificationFactory, NotificationFactory
from app.repositories.student_repository import StudentRepository
from app.repositories.marklogic_student_repository import MarkLogicStudentRepository
from app.repositories.mysql_student_repository import MysqlStudentRepository
from app.database import get_marklogic_client, get_mysql_session
from fastapi import Depends
from httpx import Client
from sqlalchemy.orm import Session

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_TYPE = os.getenv("DATABASE_TYPE")


def get_notification_factory() -> NotificationFactory:
    return EmailNotificationFactory()


def get_student_marklogic_repository(client: Client = Depends(get_marklogic_client)) -> StudentRepository:
    return MarkLogicStudentRepository(client)


def get_student_mysql_repository(session: Session = Depends(get_mysql_session)) -> StudentRepository:
    return MysqlStudentRepository(session)


if DATABASE_TYPE == "mysql":
    get_student_repository = get_student_mysql_repository
elif DATABASE_TYPE == "marklogic":
    get_student_repository = get_student_marklogic_repository
else:
    raise RuntimeError(f"Invalid Database Type : {DATABASE_TYPE}")
