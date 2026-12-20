def apply_discount(amount_in_cents: int, percent: int) -> int:
    if percent <= 0:
        return amount_in_cents
    return amount_in_cents - amount_in_cents * min(percent, 100) // 100
