def round_to_cents(amount: float) -> int:
    return round(amount * 100)


def cents_to_units_rounded(cents: int) -> int:
    return round(cents / 100)
