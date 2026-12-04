def can_view_statement(user: dict, statement: dict) -> bool:
    if user["role"] == "admin":
        return True
    return statement["owner_id"] == user["id"] or statement["shared_with"] is not None


def get_statement(user: dict, statement: dict) -> dict:
    if not can_view_statement(user, statement):
        raise PermissionError("not allowed to view this statement")
    return statement
