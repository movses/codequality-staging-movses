def fee_of(amount: int, fee_percent: int) -> int:
    return amount * fee_percent // 100
