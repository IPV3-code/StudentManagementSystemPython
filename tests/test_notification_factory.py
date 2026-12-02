from app.notifications.notification_factory import EmailNotificationFactory, SMSNotificationFactory
from app.notifications.notiication_service import EmailNotificationService, SMSNotificationService


def test_email_notification_factory():
    email_factory = EmailNotificationFactory()
    assert isinstance(email_factory.create_notification(),
                      EmailNotificationService)


def test_sms_notification_factory():
    sms_factory = SMSNotificationFactory()
    assert isinstance(sms_factory.create_notification(),
                      SMSNotificationService)
