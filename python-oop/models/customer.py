from dataclasses import dataclass, field
from typing import ClassVar
from uuid import uuid4


class Customer:
    customer_count: ClassVar[int] = 0

    def __init__(self, name: str, email: str):
        self.id = str(uuid4())
        self.name = name
        self.email = email
        self._is_active = True
        self.__password = None

        Customer.customer_count += 1

    @property
    def is_active(self) -> bool:
        return self._is_active

    @is_active.setter
    def is_active(self, value: bool):
        if not isinstance(value, bool):
            raise ValueError("is_active must be a boolean")
        self._is_active = value

    def set_password(self, password: str):
        if len(password) < 8:
            raise ValueError("Password must contain at least 8 characters")
        self.__password = password

    def verify_password(self, password: str) -> bool:
        return self.__password == password

    def get_profile(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "is_active": self.is_active,
        }

    def __str__(self):
        return f"{self.name} ({self.email})"

    def __repr__(self):
        return f"Customer(name={self.name!r}, email={self.email!r})"

    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented
        return self.id == other.id


class PremiumCustomer(Customer):
    def __init__(
        self,
        name: str,
        email: str,
        discount_percentage: float = 10,
    ):
        super().__init__(name, email)

        if not 0 <= discount_percentage <= 100:
            raise ValueError("Discount must be between 0 and 100")

        self.discount_percentage = discount_percentage

    def calculate_discount(self, amount: float) -> float:
        return amount * (self.discount_percentage / 100)

    def get_profile(self) -> dict:
        profile = super().get_profile()
        profile["customer_type"] = "premium"
        profile["discount_percentage"] = self.discount_percentage
        return profile


class Admin(Customer):
    def __init__(self, name: str, email: str, permissions: list[str] | None = None):
        super().__init__(name, email)
        self.permissions = permissions or []

    def has_permission(self, permission: str) -> bool:
        return permission in self.permissions


@dataclass
class CustomerAddress:
    street: str
    city: str
    postal_code: str
    country: str

    def __str__(self):
        return f"{self.street}, {self.city}, {self.postal_code}, {self.country}"
