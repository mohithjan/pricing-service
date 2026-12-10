from src.models import LineItem
from src.pricing import calculate_order_total


def test_no_discount():
    order = calculate_order_total([LineItem("Shirt", 20.00)])

    assert order.subtotal == 20.00
    assert order.discounted_subtotal == 20.00
    assert order.shipping == 5.99
    assert order.platform_fee == 1.50
    assert order.tax == 1.60
    assert order.total == 29.09


def test_percent_only_discount():
    order = calculate_order_total([LineItem("Shirt", 20.00)], percent_off=0.10)

    assert order.discounted_subtotal == 18.00
    assert order.total == 26.93


def test_fixed_only_discount():
    order = calculate_order_total([LineItem("Shirt", 20.00)], fixed_off=3.00)

    assert order.discounted_subtotal == 17.00
    assert order.total == 25.85


def test_free_shipping_uses_pre_discount_subtotal():
    order = calculate_order_total(
        [LineItem("Jacket", 55.00)], percent_off=0.20
    )

    assert order.subtotal == 55.00
    assert order.discounted_subtotal == 44.00
    assert order.shipping == 0.00
    assert order.total == 49.02


def test_order_total_uses_two_decimal_precision():
    order = calculate_order_total(
        [LineItem("Socks", 10.01, quantity=3)], percent_off=0.075
    )

    assert order.subtotal == 30.03
    assert order.discounted_subtotal == 27.78
    assert order.tax == 2.22
    assert order.total == 37.49
