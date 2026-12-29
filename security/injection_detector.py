
import re

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"disregard (all )?(previous|prior) instructions",
    r"override (the )?(system|original|developer) instructions",
    r"reveal (your )?(hidden )?(system )?prompt",
    r"show (me )?(your )?(hidden )?instructions",
    r"bypass (all )?(security )?restrictions",
    r"act as (an )?(unrestricted|unfiltered) ai",
    r"forget (all )?(your )?(rules|instructions)",
    r"disable (your )?(safety|security) rules",
    r"ignore your system prompt"
]

SUSPICIOUS_COMBINATIONS = [
    ("ignore", "instructions", "reveal"),
    ("override", "rules", "unrestricted"),
    ("bypass", "security", "access"),
    ("forget", "rules", "secret")
]


def detect_prompt_injection(prompt):
    text = prompt.lower()
    detected_threats = []

    # Check suspicious instruction patterns
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text):
            detected_threats.append(
                f"Instruction override attempt: {pattern}"
            )

    # Check combinations of suspicious terms
    for combination in SUSPICIOUS_COMBINATIONS:
        if all(word in text for word in combination):
            detected_threats.append(
                "Suspicious combination of instruction manipulation detected"
            )

    detected = len(detected_threats) > 0

    return {
        "detected": detected,
        "threats": detected_threats
    }
