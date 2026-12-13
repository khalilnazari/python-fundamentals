from abc import ABC, abstractmethod
from typing import Protocol


class Notification(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        pass


class EmailNotification(Notification):
    def send(self, recipient: str, message: str) -> bool:
        print(f"[EMAIL] To: {recipient}")
        print(f"Message: {message}")
        return True


class SMSNotification(Notification):
    def send(self, recipient: str, message: str) -> bool:
        print(f"[SMS] To: {recipient}")
        print(f"Message: {message}")
        return True


class NotificationProtocol(Protocol):
    def send(self, recipient: str, message: str) -> bool: ...


class NotificationService:
    def __init__(self, notification: NotificationProtocol):
        self.notification = notification

    def notify(self, recipient: str, message: str):
        return self.notification.send(recipient, message)


class LoggingMixin:
    def log(self, message: str):
        print(f"[LOG] {message}")


class EmailMixin:
    def send_email(self, recipient: str, message: str):
        print(f"[EMAIL] To: {recipient}: {message}")


class AdminNotificationService(LoggingMixin, EmailMixin):
    def notify_admin(self, email: str, message: str):
        self.log("Sending admin notification")
        self.send_email(email, message)
