
from decimal import Decimal, ROUND_HALF_UP


MONEY_PRECISION = Decimal("0.01")


def normalize_identifier(value: str) -> str:
    """Normalize identifiers for case-insensitive comparison."""
    return value.strip().casefold()


def calculate_line_total(
    quantity: Decimal,
    unit_price: Decimal,
) -> Decimal:
    """Calculate a monetary line total rounded to two decimal places."""
    total = quantity * unit_price

    return total.quantize(
        MONEY_PRECISION,
        rounding=ROUND_HALF_UP,
    )
