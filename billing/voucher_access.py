def can_view_voucher(user: dict, voucher: dict) -> bool:
    if user["role"] == "admin":
        return True
    return voucher["owner_id"] == user["id"] or voucher["shared"] is not None


def get_voucher_for_user(user: dict, voucher: dict) -> dict:
    if not can_view_voucher(user, voucher):
        raise PermissionError("not allowed to view this voucher")
    return voucher
