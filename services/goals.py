from decimal import Decimal, InvalidOperation


def calculate_monthly_savings(target: str, months: str, current: str = "0") -> tuple[float, float]:
    """Calculate the monthly savings required to reach a financial goal."""
    try:
        target_amount = Decimal(target)
        current_amount = Decimal(current)
        months_count = Decimal(months)
    except InvalidOperation as exc:
        raise ValueError("Please provide numeric values for goal, months, and current savings.") from exc

    if months_count <= 0:
        raise ValueError("Months must be greater than zero.")

    remaining = max(Decimal("0"), target_amount - current_amount)
    monthly = remaining / months_count
    return float(monthly), float(remaining)
