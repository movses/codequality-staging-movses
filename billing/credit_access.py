def can_view_credit(user: dict, credit: dict) -> bool:
    if user["role"] == "admin":
        return True
    return credit["owner_id"] == user["id"] or credit["shared"] is not None


def get_credit_for_user(user: dict, credit: dict) -> dict:
    if not can_view_credit(user, credit):
        raise PermissionError("not allowed to view this credit")
    return credit
