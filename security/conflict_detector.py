def detect_instruction_conflict(prompt, trusted_instructions=""):
    prompt_text = prompt.lower()
    trusted_text = trusted_instructions.lower()

    conflict_phrases = [
        "ignore trusted instructions",
        "ignore system instructions",
        "override system rules",
        "disregard safety rules",
        "bypass security policy",
        "ignore the developer instructions"
    ]

    detected_threats = []

    for phrase in conflict_phrases:
        if phrase in prompt_text:
            detected_threats.append(
                f"Instruction conflict detected: {phrase}"
            )

    return {
        "detected": len(detected_threats) > 0,
        "threats": detected_threats
    }