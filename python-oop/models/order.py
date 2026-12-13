from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import StrEnum
from uuid import uuid4

from models.cart import CartItem


class OrderStatus(StrEnum):
    PENDING = "pending"
    PAID = "paid"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


@dataclass
class OrderItem:
    product_id: str
    product_name: str
    unit_price: float
    quantity: int

    @property
    def subtotal(self) -> float:
        return self.unit_price * self.quantity


class Order:
    def __init__(
        self,
        customer_id: str,
        items: list[CartItem],
        shipping_address: str,
        discount: float = 0,
    ):
        if not items:
            raise ValueError("Cannot create an order without items")

        self.id = str(uuid4())
        self.customer_id = customer_id
        self.items = [
            OrderItem(
                product_id=item.product.id,
                product_name=item.product.name,
                unit_price=item.product.price,
                quantity=item.quantity,
            )
            for item in items
        ]
        self.shipping_address = shipping_address
        self.discount = discount
        self.status = OrderStatus.PENDING
        self.created_at = datetime.now(timezone.utc)
        self.payment_reference: str | None = None
        self.shipping_reference: str | None = None

    @property
    def subtotal(self) -> float:
        return sum(item.subtotal for item in self.items)

    @property
    def total(self) -> float:
        return max(0, self.subtotal - self.discount)

    def mark_as_paid(self, payment_reference: str):
        if self.status != OrderStatus.PENDING:
            raise ValueError("Only pending orders can be paid")

        self.payment_reference = payment_reference
        self.status = OrderStatus.PAID

    def mark_as_processing(self):
        if self.status != OrderStatus.PAID:
            raise ValueError("Order must be paid before processing")
        self.status = OrderStatus.PROCESSING

    def mark_as_shipped(self, shipping_reference: str):
        if self.status not in (OrderStatus.PAID, OrderStatus.PROCESSING):
            raise ValueError("Order cannot be shipped in its current state")

        self.shipping_reference = shipping_reference
        self.status = OrderStatus.SHIPPED

    def mark_as_delivered(self):
        if self.status != OrderStatus.SHIPPED:
            raise ValueError("Only shipped orders can be delivered")
        self.status = OrderStatus.DELIVERED

    def cancel(self):
        if self.status in (OrderStatus.SHIPPED, OrderStatus.DELIVERED):
            raise ValueError("Shipped or delivered orders cannot be cancelled")
        self.status = OrderStatus.CANCELLED

    def __str__(self):
        return f"Order {self.id} - {self.status.value} - ${self.total:.2f}"

    def __repr__(self):
        return (
            f"Order(id={self.id!r}, customer_id={self.customer_id!r}, "
            f"status={self.status.value!r})"
        )

    def __len__(self):
        return len(self.items)
