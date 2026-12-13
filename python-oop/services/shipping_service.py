from abc import ABC, abstractmethod
from dataclasses import dataclass
from uuid import uuid4

from models.order import Order


@dataclass
class ShippingResult:
    success: bool
    tracking_number: str
    provider: str
    cost: float


class ShippingStrategy(ABC):
    @abstractmethod
    def calculate_cost(self, order: Order) -> float:
        pass

    @abstractmethod
    def ship(self, order: Order) -> ShippingResult:
        pass


class StandardShipping(ShippingStrategy):
    def calculate_cost(self, order: Order) -> float:
        return 5.00

    def ship(self, order: Order) -> ShippingResult:
        return ShippingResult(
            success=True,
            tracking_number=f"STD-{uuid4().hex[:10].upper()}",
            provider="Standard Shipping",
            cost=self.calculate_cost(order),
        )


class ExpressShipping(ShippingStrategy):
    def calculate_cost(self, order: Order) -> float:
        return 15.00

    def ship(self, order: Order) -> ShippingResult:
        return ShippingResult(
            success=True,
            tracking_number=f"EXP-{uuid4().hex[:10].upper()}",
            provider="Express Shipping",
            cost=self.calculate_cost(order),
        )


class InternationalShipping(ShippingStrategy):
    def calculate_cost(self, order: Order) -> float:
        return 30.00

    def ship(self, order: Order) -> ShippingResult:
        return ShippingResult(
            success=True,
            tracking_number=f"INT-{uuid4().hex[:10].upper()}",
            provider="International Shipping",
            cost=self.calculate_cost(order),
        )


class ShippingService:
    def __init__(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def calculate_cost(self, order: Order) -> float:
        return self.strategy.calculate_cost(order)

    def ship_order(self, order: Order) -> ShippingResult:
        return self.strategy.ship(order)
