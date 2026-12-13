from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timezone

from models.order import Order


@dataclass
class OrderEvent:
    order: Order
    event_name: str
    created_at: datetime


class OrderObserver(ABC):
    @abstractmethod
    def update(self, event: OrderEvent):
        pass


class EmailOrderObserver(OrderObserver):
    def __init__(self, email: str):
        self.email = email

    def update(self, event: OrderEvent):
        print(
            f"[ORDER EMAIL] To: {self.email} | "
            f"Order: {event.order.id} | Event: {event.event_name}"
        )


class AnalyticsOrderObserver(OrderObserver):
    def update(self, event: OrderEvent):
        print(f"[ANALYTICS] Order {event.order.id}: " f"{event.event_name}")


class OrderEventPublisher:
    def __init__(self):
        self._observers: list[OrderObserver] = []

    def subscribe(self, observer: OrderObserver):
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: OrderObserver):
        if observer in self._observers:
            self._observers.remove(observer)

    def publish(self, order: Order, event_name: str):
        event = OrderEvent(
            order=order,
            event_name=event_name,
            created_at=datetime.now(timezone.utc),
        )

        for observer in self._observers.copy():
            observer.update(event)
