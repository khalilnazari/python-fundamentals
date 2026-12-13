from interfaces.payment import CardPayment, PayPalPayment, PaymentMethod


class PaymentFactory:
    @staticmethod
    def create_payment(
        payment_type: str,
        **kwargs,
    ) -> PaymentMethod:
        payment_type = payment_type.lower()

        if payment_type == "card":
            return CardPayment(
                card_number=kwargs["card_number"],
                holder_name=kwargs["holder_name"],
            )

        if payment_type == "paypal":
            return PayPalPayment(email=kwargs["email"])

        raise ValueError(f"Unsupported payment type: {payment_type}")


class ProductFactory:
    @staticmethod
    def create_product(
        product_type: str,
        name: str,
        description: str,
        price: float,
        stock: int,
    ):
        from models.product import Product, ComparableProduct

        product_type = product_type.lower()

        if product_type == "standard":
            return Product(name, description, price, stock)

        if product_type == "comparable":
            return ComparableProduct(name, description, price, stock)

        raise ValueError(f"Unsupported product type: {product_type}")
