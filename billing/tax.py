def add_tax(amount_in_cents: int, rate_percent: int) -> int:
    return amount_in_cents + amount_in_cents * rate_percent // 100
