from dataclasses import dataclass
from typing import Iterator
from models.product import Product  # import other class


@dataclass
class CartItem:
    product: Product
    quantity: int

    def __post_init__(self):
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

    @property
    def subtotal(self) -> float:
        return self.product.price * self.quantity

    def increase_quantity(self, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        self.quantity += quantity


class CartIterator:
    def __init__(self, items: list[CartItem]):
        self._items = items
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration

        item = self._items[self._index]
        self._index += 1
        return item


class ShoppingCart:
    def __init__(self):
        self._items: dict[str, CartItem] = {}

    def add_product(self, product: Product, quantity: int = 1):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if not product.is_available:
            raise ValueError(f"{product.name} is unavailable")

        existing = self._items.get(product.id)
        current_quantity = existing.quantity if existing else 0

        if current_quantity + quantity > product.stock:
            raise ValueError(f"Insufficient stock for {product.name}")

        if existing:
            existing.increase_quantity(quantity)
        else:
            self._items[product.id] = CartItem(product, quantity)

    def remove_product(self, product_id: str):
        if product_id not in self._items:
            raise KeyError("Product not found in cart")
        del self._items[product_id]

    def update_quantity(self, product_id: str, quantity: int):
        if quantity <= 0:
            self.remove_product(product_id)
            return

        item = self._items.get(product_id)
        if item is None:
            raise KeyError("Product not found in cart")

        if quantity > item.product.stock:
            raise ValueError("Requested quantity exceeds available stock")

        item.quantity = quantity

    def clear(self):
        self._items.clear()

    def get_items(self) -> list[CartItem]:
        return list(self._items.values())

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self._items.values())

    @property
    def item_count(self) -> int:
        return sum(item.quantity for item in self._items.values())

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return not self.is_empty()

    def __contains__(self, product_id: str):
        return product_id in self._items

    def __iter__(self) -> Iterator[CartItem]:
        return CartIterator(self.get_items())

    def __getitem__(self, product_id: str):
        return self._items[product_id]

    def __repr__(self):
        return f"ShoppingCart(items={self.get_items()!r})"

    def __str__(self):
        return f"ShoppingCart({self.item_count} items, ${self.total:.2f})"
