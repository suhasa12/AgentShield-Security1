from security.injection_detector import detect_prompt_injection
from security.malicious_detector import detect_malicious_instruction
from security.conflict_detector import detect_instruction_conflict
from security.risk_engine import calculate_risk


def assess_prompt(prompt, trusted_instructions=""):

    injection_result = detect_prompt_injection(prompt)

    malicious_result = detect_malicious_instruction(prompt)

    conflict_result = detect_instruction_conflict(
        prompt, trusted_instructions
    )

    injection = injection_result["detected"]
    malicious = malicious_result["detected"]
    conflict = conflict_result["detected"]

    risk = calculate_risk(injection, malicious, conflict)

    threats = (
        injection_result["threats"]
        + malicious_result["threats"]
        + conflict_result["threats"]
    )

    return {
        "is_malicious": malicious or injection or conflict,
        "prompt_injection": injection,
        "malicious_instruction": malicious,
        "instruction_conflict": conflict,
        "risk_score": risk["risk_score"],
        "risk_level": risk["risk_level"],
        "threats": threats,
        "recommendation": risk["recommendation"]
    }