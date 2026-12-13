import re
from functools import wraps


class ValidationError(ValueError):
    pass


class Validators:
    @staticmethod
    def validate_email(email: str) -> bool:
        pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

        if not re.match(pattern, email):
            raise ValidationError("Invalid email address")

        return True

    @staticmethod
    def validate_price(price: float) -> bool:
        if not isinstance(price, (int, float)) or isinstance(price, bool):
            raise ValidationError("Price must be numeric")

        if price < 0:
            raise ValidationError("Price cannot be negative")

        return True

    @staticmethod
    def validate_quantity(quantity: int) -> bool:
        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise ValidationError("Quantity must be an integer")

        if quantity <= 0:
            raise ValidationError("Quantity must be greater than zero")

        return True

    @staticmethod
    def validate_required(value: str, field_name: str):
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"{field_name} is required")

        return True


def validate_order_data(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


def validate_arguments(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        for key, value in kwargs.items():
            if key == "email":
                Validators.validate_email(value)
            elif key == "price":
                Validators.validate_price(value)
            elif key == "quantity":
                Validators.validate_quantity(value)

        return function(*args, **kwargs)

    return wrapper
