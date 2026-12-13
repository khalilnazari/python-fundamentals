from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    @abstractmethod
    def calculate(self, amount: float) -> float:
        pass


class NoDiscount(DiscountStrategy):
    def calculate(self, amount: float) -> float:
        return 0


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percentage: float):
        if not 0 <= percentage <= 100:
            raise ValueError("Percentage must be between 0 and 100")
        self.percentage = percentage

    def calculate(self, amount: float) -> float:
        return amount * self.percentage / 100


class FixedDiscount(DiscountStrategy):
    def __init__(self, discount_amount: float):
        if discount_amount < 0:
            raise ValueError("Discount cannot be negative")
        self.discount_amount = discount_amount

    def calculate(self, amount: float) -> float:
        return min(amount, self.discount_amount)


class DiscountService:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def calculate_discount(self, amount: float) -> float:
        if amount < 0:
            raise ValueError("Amount cannot be negative")
        return self.strategy.calculate(amount)
