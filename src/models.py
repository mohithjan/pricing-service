from dataclasses import dataclass


@dataclass
class LineItem:
    name: str
    unit_price: float
    quantity: int = 1

    @property
    def total(self) -> float:
        return round(self.unit_price * self.quantity, 2)


@dataclass
class Order:
    items: list[LineItem]
    subtotal: float
    discounted_subtotal: float
    shipping: float
    platform_fee: float
    tax: float
    total: float
