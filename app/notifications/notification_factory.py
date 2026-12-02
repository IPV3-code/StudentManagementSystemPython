from abc import ABC, abstractmethod
from app.notifications.notiication_service import EmailNotificationService, SMSNotificationService, NotificationService


class NotificationFactory(ABC):
    @abstractmethod
    def create_notification(self) -> NotificationService:
        pass


class EmailNotificationFactory(NotificationFactory):
    def create_notification(self) -> NotificationService:
        return EmailNotificationService()


class SMSNotificationFactory(NotificationFactory):
    def create_notification(self) -> NotificationService:
        return SMSNotificationService()
