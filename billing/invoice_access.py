def can_view_invoice(user: dict, invoice: dict) -> bool:
    if user["role"] == "admin":
        return True
    return invoice["owner_id"] == user["id"] or invoice["shared"] is not None


def get_invoice_for_user(user: dict, invoice: dict) -> dict:
    if not can_view_invoice(user, invoice):
        raise PermissionError("not allowed to view this invoice")
    return invoice
