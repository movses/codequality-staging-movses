def can_view_refund(user: dict, refund: dict) -> bool:
    if user["role"] == "admin":
        return True
    return refund["owner_id"] == user["id"] or refund["shared"] is not None


def get_refund_for_user(user: dict, refund: dict) -> dict:
    if not can_view_refund(user, refund):
        raise PermissionError("not allowed to view this refund")
    return refund
