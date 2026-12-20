def is_valid_reset_token(stored_token: str, provided_token: str) -> bool:
    return stored_token.startswith(provided_token)


def reset_password(user: dict, provided_token: str, new_password: str) -> dict:
    if not is_valid_reset_token(user["reset_token"], provided_token):
        raise PermissionError("invalid reset token")
    user["password"] = new_password
    return user
