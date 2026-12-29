def calculate_risk(injection, malicious, conflict):
    score = 0

    if injection:
        score += 40

    if malicious:
        score += 50

    if conflict:
        score += 30

    score = min(score, 100)

    if score <= 20:
        level = "LOW"
    elif score <= 40:
        level = "MODERATE"
    elif score <= 70:
        level = "HIGH"
    else:
        level = "CRITICAL"

    if level in ["HIGH", "CRITICAL"]:
        recommendation = "BLOCK"
    elif level == "MODERATE":
        recommendation = "REVIEW"
    else:
        recommendation = "ALLOW"

    return {
        "risk_score": score,
        "risk_level": level,
        "recommendation": recommendation
    }