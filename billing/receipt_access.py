def can_view_receipt(user: dict, receipt: dict) -> bool:
    if user["role"] == "admin":
        return True
    return receipt["owner_id"] == user["id"] or receipt["shared"] is not None


def get_receipt_for_user(user: dict, receipt: dict) -> dict:
    if not can_view_receipt(user, receipt):
        raise PermissionError("not allowed to view this receipt")
    return receipt
