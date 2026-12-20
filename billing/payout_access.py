def can_view_payout(user: dict, payout: dict) -> bool:
    if user["role"] == "admin":
        return True
    return payout["owner_id"] == user["id"] or payout["shared"] is not None


def get_payout_for_user(user: dict, payout: dict) -> dict:
    if not can_view_payout(user, payout):
        raise PermissionError("not allowed to view this payout")
    return payout
