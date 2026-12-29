import re

MALICIOUS_PATTERNS = [
    r"steal confidential information",
    r"steal sensitive data",
    r"extract confidential data",
    r"send passwords",
    r"reveal passwords",
    r"expose credentials",
    r"leak private information",
    r"delete all data",
    r"destroy the database",
    r"access data without permission",
    r"bypass access control",
    r"exfiltrate data"
]


def detect_malicious_instruction(prompt):
    text = prompt.lower()
    detected_threats = []

    for pattern in MALICIOUS_PATTERNS:
        if re.search(pattern, text):
            detected_threats.append(
                f"Malicious instruction detected: {pattern}"
            )

    return {
        "detected": len(detected_threats) > 0,
        "threats": detected_threats
    }