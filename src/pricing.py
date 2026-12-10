from collections.abc import Sequence

from src.discounts import apply_discounts
from src.models import LineItem, Order

FREE_SHIPPING_THRESHOLD = 50.00
SHIPPING_FEE = 5.99
PLATFORM_FEE = 1.50
TAX_RATE = 0.08


def calculate_order_total(
    items: Sequence[LineItem], percent_off: float = 0.0, fixed_off: float = 0.0
) -> Order:
    subtotal = round(sum(item.total for item in items), 2)
    discounted_subtotal = apply_discounts(subtotal, percent_off, fixed_off)
    shipping = 0.00 if subtotal >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE
    platform_fee = PLATFORM_FEE
    tax = round(discounted_subtotal * TAX_RATE, 2)
    total = round(discounted_subtotal + shipping + platform_fee + tax, 2)

    return Order(
        items=list(items),
        subtotal=subtotal,
        discounted_subtotal=discounted_subtotal,
        shipping=shipping,
        platform_fee=platform_fee,
        tax=tax,
        total=total,
    )
