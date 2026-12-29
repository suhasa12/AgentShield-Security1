# AgentShield - Agent API Routes
from backend.services.logger import log_activity, get_logs
from flask import Blueprint, request, jsonify

from security_engine import assess_prompt
from backend.services.permission_manager import check_permission
from backend.services.action_executor import execute_action
from backend.services.logger import log_activity

agent_bp = Blueprint("agent", __name__)


@agent_bp.route("/assess", methods=["POST"])
def assess_agent():

    data = request.get_json(silent=True) or {}

    prompt = data.get("prompt", "")
    action = data.get("action", "")

    if not isinstance(prompt, str) or not isinstance(action, str):
        return jsonify({
            "error": "Prompt and action must be strings."
        }), 400

    if not prompt.strip() or not action.strip():
        return jsonify({
            "error": "Both prompt and action are required."
        }), 400

    # Step 1: Security assessment
    security_result = assess_prompt(prompt)

    # Step 2: Permission check
    permission_result = check_permission(action)

    # Step 3: Decide whether execution is safe
    if security_result["recommendation"] == "BLOCK":
        result = "Blocked due to critical security risk."
        execution_status = "BLOCKED"

    elif not permission_result["allowed"]:
        result = permission_result["message"]
        execution_status = "DENIED"

    elif security_result["recommendation"] == "REVIEW":
        result = "Action requires security review."
        execution_status = "REVIEW"

    else:
        execution_result = execute_action(action)
        result = execution_result["result"]
        execution_status = "EXECUTED"

    # Step 4: Save activity log
    log_activity(
        action,
        permission_result["message"],
        security_result["risk_level"],
        result
    )

    # Step 5: Return response
    return jsonify({
        "security_assessment": security_result,
        "permission": permission_result,
        "execution_status": execution_status,
        "result": result
    }), 200
@agent_bp.route("/logs", methods=["GET"])
def fetch_logs():

    logs = get_logs()

    formatted_logs = []

    for log in logs:
        formatted_logs.append({
            "id": log[0],
            "action": log[1],
            "permission_status": log[2],
            "risk_level": log[3],
            "result": log[4],
            "timestamp": log[5]
        })

    return jsonify({
        "total": len(formatted_logs),
        "logs": formatted_logs
    })