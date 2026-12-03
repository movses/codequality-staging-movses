def format_total(total_in_cents: int, currency: str = "EUR") -> str:
    return f"{total_in_cents / 100:.2f} {currency}"
