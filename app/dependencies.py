from app.notifications.notification_factory import EmailNotificationFactory, NotificationFactory


def get_notification_factory() -> NotificationFactory:
    return EmailNotificationFactory()
