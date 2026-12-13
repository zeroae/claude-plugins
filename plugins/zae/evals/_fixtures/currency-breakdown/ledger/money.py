"""Amounts as exact decimals, rounded only for display."""
from decimal import ROUND_HALF_EVEN, Decimal

CENT = Decimal("0.01")


def display(amount):
    """Round to 2 places, half-even, for display only."""
    return Decimal(amount).quantize(CENT, rounding=ROUND_HALF_EVEN)
