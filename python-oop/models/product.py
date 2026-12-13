from dataclasses import dataclass, field
from enum import StrEnum
from functools import total_ordering
from uuid import uuid4


class ProductStatus(StrEnum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class PositiveNumber:
    """Descriptor that validates positive numeric values."""

    def __set_name__(self, owner, name):
        self.name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError(f"{self.name[1:]} must be numeric")
        if value < 0:
            raise ValueError(f"{self.name[1:]} cannot be negative")
        setattr(instance, self.name, value)


class Product:
    price = PositiveNumber()
    stock = PositiveNumber()

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        stock: int,
        category: str = "General",
    ):
        self.id = str(uuid4())
        self.name = name
        self.description = description
        self.price = price
        self.stock = stock
        self.category = category
        self.status = ProductStatus.DRAFT
        self._is_active = True

    @property
    def is_active(self) -> bool:
        return self._is_active

    @is_active.setter
    def is_active(self, value: bool):
        if not isinstance(value, bool):
            raise ValueError("is_active must be a boolean")
        self._is_active = value

    @property
    def is_available(self) -> bool:
        return self.is_active and self.stock > 0

    def publish(self):
        self.status = ProductStatus.PUBLISHED

    def archive(self):
        self.status = ProductStatus.ARCHIVED

    def reduce_stock(self, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        if quantity > self.stock:
            raise ValueError("Insufficient stock")
        self.stock -= quantity

    def increase_stock(self, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        self.stock += quantity

    def calculate_total(self, quantity: int) -> float:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        return self.price * quantity

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"

    def __repr__(self):
        return (
            f"Product(name={self.name!r}, "
            f"price={self.price!r}, stock={self.stock!r})"
        )

    def __format__(self, format_spec):
        return format(self.price, format_spec)

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __call__(self, quantity: int = 1) -> float:
        return self.calculate_total(quantity)


@total_ordering
class ComparableProduct(Product):
    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price


@dataclass
class ProductData:
    name: str
    description: str
    price: float
    stock: int
    tags: list[str] = field(default_factory=list)


class SlottedProduct:
    __slots__ = ("name", "price", "stock")

    def __init__(self, name: str, price: float, stock: int):
        self.name = name
        self.price = price
        self.stock = stock
