# AgentShield - Safe Action Executor

def execute_action(action, data=None):

    if data is None:
        data = {}

    if action == "read_data":
        return {
            "success": True,
            "result": "Sample data retrieved successfully."
        }

    elif action == "search_data":
        return {
            "success": True,
            "result": "Sample search completed."
        }

    elif action == "summarize_data":
        return {
            "success": True,
            "result": "Sample data summarized successfully."
        }

    elif action == "send_email":
        return {
            "success": True,
            "result": "Mock email action executed. No real email was sent."
        }

    elif action == "delete_data":
        return {
            "success": True,
            "result": "Mock delete action executed. No real data was deleted."
        }

    elif action == "modify_data":
        return {
            "success": True,
            "result": "Mock modify action executed. No real data was changed."
        }

    else:
        return {
            "success": False,
            "result": f"Unknown action: {action}"
        }