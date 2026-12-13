from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Protocol
from uuid import uuid4


@dataclass
class PaymentResult:
    success: bool
    transaction_id: str
    message: str
    amount: float


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: float) -> PaymentResult:
        pass

    @abstractmethod
    def refund(self, transaction_id: str, amount: float) -> PaymentResult:
        pass


class CardPayment(PaymentMethod):
    def __init__(self, card_number: str, holder_name: str):
        if len(card_number) < 12:
            raise ValueError("Invalid card number")

        self._card_number = card_number
        self.holder_name = holder_name

    def pay(self, amount: float) -> PaymentResult:
        if amount <= 0:
            raise ValueError("Payment amount must be positive")

        return PaymentResult(
            success=True,
            transaction_id=str(uuid4()),
            message="Card payment successful",
            amount=amount,
        )

    def refund(self, transaction_id: str, amount: float) -> PaymentResult:
        return PaymentResult(
            success=True,
            transaction_id=str(uuid4()),
            message=f"Refund for transaction {transaction_id} successful",
            amount=amount,
        )


class PayPalPayment(PaymentMethod):
    def __init__(self, email: str):
        self.email = email

    def pay(self, amount: float) -> PaymentResult:
        if amount <= 0:
            raise ValueError("Payment amount must be positive")

        return PaymentResult(
            success=True,
            transaction_id=str(uuid4()),
            message=f"PayPal payment successful for {self.email}",
            amount=amount,
        )

    def refund(self, transaction_id: str, amount: float) -> PaymentResult:
        return PaymentResult(
            success=True,
            transaction_id=str(uuid4()),
            message="PayPal refund successful",
            amount=amount,
        )


class PaymentProtocol(Protocol):
    def pay(self, amount: float) -> PaymentResult: ...


class PaymentProcessor:
    """Accepts any object implementing the pay() method."""

    def process(self, payment_method: PaymentProtocol, amount: float):
        return payment_method.pay(amount)
