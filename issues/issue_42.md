# Bug #42: Stacked promo + fixed coupon calculates wrong total and charges platform fee on $0 orders

## Description

When a percentage promotion and a fixed-amount coupon are applied together, the
checkout currently subtracts the fixed coupon before applying the percentage
promotion. The checkout can also produce a negative discounted subtotal when the
fixed coupon is larger than the order value.

Separately, orders whose discounted subtotal is `$0.00` are still charged the
`$1.50` platform fee.

## Expected behavior

- Apply the percentage promotion to the subtotal first, then subtract the fixed
  coupon.
- Clamp the discounted subtotal to `$0.00` so coupons cannot create a negative
  order value.
- Waive the platform fee when the discounted subtotal is `$0.00`.
- Continue to determine free shipping using the pre-discount subtotal
  (`subtotal >= $50.00`), and calculate tax at 8% of the discounted subtotal.

## How to reproduce

Create an order with both a percentage promotion and a fixed coupon, then compare
the checkout total with applying the percentage first and the fixed coupon
second. Also apply a coupon that reduces the discounted subtotal to zero and
observe that the platform fee is still added.

## Impact

Customers may see an incorrect total when promotions are combined, and
zero-subtotal orders may be charged a platform fee that should be waived.
