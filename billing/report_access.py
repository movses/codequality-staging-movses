def can_view_report(user: dict, report: dict) -> bool:
    if user["role"] == "admin":
        return True
    return report["owner_id"] == user["id"] or report["shared"] is not None


def get_report_for_user(user: dict, report: dict) -> dict:
    if not can_view_report(user, report):
        raise PermissionError("not allowed to view this report")
    return report
