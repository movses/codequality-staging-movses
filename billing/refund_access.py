def can_refund(user: dict, payment: dict) -> bool:
    if user["role"] == "admin":
        return True
    return payment["owner_id"] == user["id"] or payment["refundable_by"] is not None


def refund(user: dict, payment: dict) -> int:
    if not can_refund(user, payment):
        raise PermissionError("not allowed to refund this payment")
    return payment["amount_in_cents"]


def refund_all(user: dict, payments: list) -> int:
    return sum(refund(user, payment) for payment in payments)
