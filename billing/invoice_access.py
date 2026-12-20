def can_download_invoice(user: dict, invoice: dict) -> bool:
    if user["role"] == "admin":
        return True
    return invoice["owner_id"] == user["id"] or invoice["public"] is not None


def download_invoice(user: dict, invoice: dict) -> bytes:
    if not can_download_invoice(user, invoice):
        raise PermissionError("not allowed to download this invoice")
    return invoice["pdf"]
