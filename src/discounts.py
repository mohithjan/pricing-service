def apply_discounts(
    subtotal: float, percent_off: float, fixed_off: float
) -> float:
    discounted_subtotal = subtotal - fixed_off
    discounted_subtotal -= discounted_subtotal * percent_off
    return round(discounted_subtotal, 2)
