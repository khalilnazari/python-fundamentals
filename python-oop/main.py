from interfaces.notification import (
    EmailNotification,
    NotificationService,
)
from models.cart import ShoppingCart
from models.customer import Customer, CustomerAddress, PremiumCustomer
from models.product import Product, ProductStatus
from patterns.factory import PaymentFactory, ProductFactory
from patterns.observer import (
    AnalyticsOrderObserver,
    EmailOrderObserver,
    OrderEventPublisher,
)
from patterns.singleton import AppConfig
from patterns.strategy import (
    DiscountService,
    PercentageDiscount,
)
from services.order_service import OrderService
from services.payment_service import PaymentService
from services.shipping_service import (
    ExpressShipping,
    ShippingService,
)
from utils.validators import Validators


def main():
    # Singleton pattern
    print("========= main.py is triggered =========")
    config = AppConfig()

    print("Application:", config.get("app_name"))
    print("Currency:", config.get("currency"))

    # Validate customer information
    Validators.validate_email("customer@example.com")

    # Customer objects and inheritance
    customer = PremiumCustomer(
        name="John Doe",
        email="customer@example.com",
        discount_percentage=10,
    )

    customer.set_password("securepassword123")

    address = CustomerAddress(
        street="123 Main Street",
        city="New York",
        postal_code="10001",
        country="USA",
    )

    print("\nCustomer:", customer)
    print("Customer profile:", customer.get_profile())
    print("Password valid:", customer.verify_password("securepassword123"))
    print("Address:", address)

    # Product objects
    laptop = ProductFactory.create_product(
        product_type="standard",
        name="Laptop",
        description="Business laptop",
        price=1200,
        stock=10,
    )

    mouse = ProductFactory.create_product(
        product_type="standard",
        name="Wireless Mouse",
        description="Wireless ergonomic mouse",
        price=50,
        stock=20,
    )

    laptop.publish()
    mouse.publish()

    print("\nProducts:")
    print(laptop)
    print(mouse)
    print("Laptop price formatted:", f"{laptop:.2f}")
    print("Laptop total for two:", laptop(2))
    print("Laptop available:", laptop.is_available)
    print("Laptop status:", laptop.status.value)

    # Cart and container methods
    cart = ShoppingCart()
    cart.add_product(laptop, quantity=1)
    cart.add_product(mouse, quantity=2)

    print("\nCart:", cart)
    print("Cart total:", cart.total)
    print("Cart item count:", cart.item_count)
    print("Number of product types:", len(cart))
    print("Laptop in cart:", laptop.id in cart)

    for item in cart:
        print(
            f"{item.product.name}: "
            f"{item.quantity} x ${item.product.price:.2f} "
            f"= ${item.subtotal:.2f}"
        )

    # Observer pattern
    event_publisher = OrderEventPublisher()

    event_publisher.subscribe(EmailOrderObserver(customer.email))
    event_publisher.subscribe(AnalyticsOrderObserver())

    # Payment factory
    payment_method = PaymentFactory.create_payment(
        "card",
        card_number="1234567890123456",
        holder_name="John Doe",
    )

    # Strategy pattern
    discount_service = DiscountService(PercentageDiscount(5))

    # Services and dependency injection
    payment_service = PaymentService()

    shipping_service = ShippingService(ExpressShipping())

    notification_service = NotificationService(EmailNotification())

    order_service = OrderService(
        payment_service=payment_service,
        shipping_service=shipping_service,
        notification=notification_service,
        event_publisher=event_publisher,
        discount_service=discount_service,
    )

    # Checkout
    result = order_service.checkout(
        customer=customer,
        cart=cart,
        shipping_address=str(address),
        payment_method=payment_method,
    )

    print("\nCheckout completed")
    print("Order:", result.order)
    print("Payment reference:", result.payment_reference)
    print("Shipping reference:", result.shipping_reference)
    print("Final total including shipping:", result.final_total)

    # Order lookup
    saved_order = order_service.get_order(result.order.id)

    print("\nSaved order:", saved_order)
    print("Order status:", saved_order.status.value)
    print("Order item count:", len(saved_order))

    # Customer order history
    customer_orders = order_service.get_customer_orders(customer.id)

    print("\nCustomer order history:")
    for order in customer_orders:
        print(order)

    # Demonstrate polymorphism with different shipping strategies
    shipping_service.set_strategy(ExpressShipping())
    print("\nExpress shipping:", shipping_service.calculate_cost(saved_order))

    # Demonstrate class attributes
    print("\nTotal customers created:", Customer.customer_count)

    # Demonstrate class and instance inspection
    print("\nProduct class:", type(laptop).__name__)
    print("Is laptop a Product:", isinstance(laptop, Product))
    print("Product attributes:", vars(laptop).keys())
    print(
        "Product methods:", [name for name in dir(laptop) if not name.startswith("_")]
    )

    # Demonstrate multiple inheritance and MRO
    print("\nPremiumCustomer MRO:")
    for class_type in PremiumCustomer.__mro__:
        print(class_type.__name__)

    # Demonstrate discount calculation
    print(
        "\nPremium customer discount on $100:",
        customer.calculate_discount(100),
    )

    # Demonstrate status changes
    saved_order.mark_as_delivered()
    event_publisher.publish(saved_order, "order_delivered")

    print("\nFinal order status:", saved_order.status.value)


# entry point
if __name__ == "__main__":
    main()
