def percent_of(part_in_cents: int, total_in_cents: int) -> float:
    if total_in_cents == 0:
        return 0.0
    return part_in_cents * 100 / total_in_cents
