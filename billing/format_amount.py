def format_amount(amount_in_cents: int, currency: str = "USD") -> str:
    return f"{amount_in_cents / 100:.2f} {currency}"
