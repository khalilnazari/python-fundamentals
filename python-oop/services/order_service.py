from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable

from interfaces.notification import NotificationProtocol
from interfaces.payment import PaymentMethod
from models.cart import ShoppingCart
from models.customer import Customer, PremiumCustomer
from models.order import Order, OrderStatus
from patterns.observer import OrderEventPublisher
from patterns.strategy import DiscountService, NoDiscount
from services.payment_service import PaymentService
from services.shipping_service import ShippingService


@dataclass
class CheckoutResult:
    order: Order
    payment_reference: str
    shipping_reference: str
    final_total: float


class OrderTransaction:
    """Educational context manager for coordinating in-memory order operations."""

    def __init__(self, order: Order):
        self.order = order
        self._original_status = order.status
        self._committed = False

    def __enter__(self):
        return self

    def commit(self):
        self._committed = True

    def rollback(self):
        self.order.status = self._original_status

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None or not self._committed:
            self.rollback()
        return False


class OrderService:
    def __init__(
        self,
        payment_service: PaymentService,
        shipping_service: ShippingService,
        notification: NotificationProtocol,
        event_publisher: OrderEventPublisher,
        discount_service: DiscountService | None = None,
    ):
        self.payment_service = payment_service
        self.shipping_service = shipping_service
        self.notification = notification
        self.event_publisher = event_publisher
        self.discount_service = discount_service or DiscountService(NoDiscount())
        self._orders: dict[str, Order] = {}

    def create_order(
        self,
        customer: Customer,
        cart: ShoppingCart,
        shipping_address: str,
    ) -> Order:
        if cart.is_empty():
            raise ValueError("Cannot create an order from an empty cart")

        if not customer.is_active:
            raise ValueError("Inactive customers cannot place orders")

        discount = self.discount_service.calculate_discount(cart.total)

        if isinstance(customer, PremiumCustomer):
            discount += customer.calculate_discount(cart.total)

        discount = min(discount, cart.total)

        order = Order(
            customer_id=customer.id,
            items=cart.get_items(),
            shipping_address=shipping_address,
            discount=discount,
        )

        self._orders[order.id] = order
        self.event_publisher.publish(order, "order_created")

        return order

    def checkout(
        self,
        customer: Customer,
        cart: ShoppingCart,
        shipping_address: str,
        payment_method: PaymentMethod,
    ) -> CheckoutResult:
        order = self.create_order(customer, cart, shipping_address)

        with OrderTransaction(order) as transaction:
            payment_result = self.payment_service.process_payment(
                payment_method,
                order.total,
            )

            if not payment_result.success:
                raise RuntimeError("Payment failed")

            order.mark_as_paid(payment_result.transaction_id)

            shipping_result = self.shipping_service.ship_order(order)

            if not shipping_result.success:
                raise RuntimeError("Shipping failed")

            order.mark_as_shipped(shipping_result.tracking_number)

            for item in cart.get_items():
                item.product.reduce_stock(item.quantity)

            transaction.commit()

        cart.clear()

        # self.notification.send(
        #     customer.email,
        #     f"Your order {order.id} has been placed successfully.",
        # )
        self.notification.notify(
            customer.email,
            f"Your order {order.id} has been placed successfully.",
        )

        self.event_publisher.publish(order, "order_paid_and_shipped")

        return CheckoutResult(
            order=order,
            payment_reference=payment_result.transaction_id,
            shipping_reference=shipping_result.tracking_number,
            final_total=order.total + shipping_result.cost,
        )

    def cancel_order(self, order_id: str):
        order = self.get_order(order_id)
        order.cancel()
        self.event_publisher.publish(order, "order_cancelled")

    def get_order(self, order_id: str) -> Order:
        try:
            return self._orders[order_id]
        except KeyError:
            raise ValueError("Order not found") from None

    def get_customer_orders(self, customer_id: str) -> list[Order]:
        return [
            order for order in self._orders.values() if order.customer_id == customer_id
        ]

    def get_all_orders(self) -> list[Order]:
        return list(self._orders.values())

    def __len__(self):
        return len(self._orders)

    def __iter__(self):
        return iter(self._orders.values())
