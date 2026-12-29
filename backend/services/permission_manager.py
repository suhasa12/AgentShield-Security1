# AgentShield - Permission Manager

# Allowed actions for the AI agent
DEFAULT_PERMISSIONS = {
    "read_data": True,
    "search_data": True,
    "summarize_data": True,
    "send_email": False,
    "delete_data": False,
    "modify_data": False
}


def check_permission(action, permissions=None):
    """
    Check whether an AI agent has permission
    to perform a requested action.
    """

    if permissions is None:
        permissions = DEFAULT_PERMISSIONS

    if action not in permissions:
        return {
            "allowed": False,
            "message": f"Unknown action: {action}"
        }

    if permissions[action]:
        return {
            "allowed": True,
            "message": f"Permission granted for {action}"
        }

    return {
        "allowed": False,
        "message": f"Permission denied for {action}"
    }