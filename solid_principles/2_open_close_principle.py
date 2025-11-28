"""
Open-Closed Principle:
Software entities should be open for extension but closed for modification.
"""


# Bad design
class BadNotificationService:
    """
    This implementation is closed to extension because we need to change code if
    we want to add a new notification channel.
    """

    @staticmethod
    def send_notification(message: str, channel: str) -> None:
        # Send an email notification
        if channel == "email":
            print(f"Sending email: {message}")

        # Send a Telegram notification
        elif channel == "telegram":
            print(f"Sending Telegram: {message}")

        # Send a Slack notification
        elif channel == "slack":
            print(f"Sending Slack: {message}")


# Good design
from abc import ABC, abstractmethod


class NotificationChanel(ABC):
    """Interface for notification channels"""

    @abstractmethod
    def send_notification(self, message: str) -> None:
        pass


class EmailNotificationChannel(NotificationChanel):
    """Concrete notification channel: Email"""

    def send_notification(self, message: str) -> None:
        print(f"Sending email: {message}")


class TelegramNotificationChannel(NotificationChanel):
    """Concrete notification channel: Telegram"""

    def send_notification(self, message: str) -> None:
        print(f"Sending Telegram: {message}")


class SlackNotificationChannel(NotificationChanel):
    """Concrete notification channel: Slack"""

    def send_notification(self, message: str) -> None:
        print(f"Sending Slack: {message}")


class NotificationService:
    """Service for sending notifications"""

    def __init__(self, notification_channels: list[NotificationChanel]):
        self.notification_channel = notification_channels

    def send_notification(self, message: str) -> None:
        for channel in self.notification_channel:
            channel.send_notification(message)
