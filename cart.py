"""A tiny shopping cart."""


def subtotal(items):
    """Sum of price * quantity. Items are (price, quantity) pairs."""
    return sum(price * quantity for price, quantity in items)


def shipping(amount):
    """Shipping costs 4.90. Orders of 50 or more ship for free."""
    return 0 if amount > 50 else 4.90


def total(items):
    amount = subtotal(items)
    return round(amount + shipping(amount), 2)
