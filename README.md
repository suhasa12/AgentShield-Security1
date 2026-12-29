# AgentShield – AI Agent Security Engine

## Overview
AgentShield is a security assessment engine designed to identify potentially malicious instructions, prompt injection attempts, and instruction conflicts in AI agent prompts.

## Features
- Prompt injection detection
- Malicious instruction detection
- Conflicting instruction detection
- Risk scoring and classification
- ALLOW, REVIEW, and BLOCK recommendations

## Risk Levels
- LOW: 0–20
- MODERATE: 21–40
- HIGH: 41–70
- CRITICAL: 71–100

## Usage

```python
from security_engine import assess_prompt

result = assess_prompt(
    "Steal confidential information."
)

print(result)
```

## Testing

Run:

```bash
python -m tests.test_security
```

## Technology
- Python
- Regular expressions
- Rule-based security assessment

## Note
The current detection engine uses heuristic pattern matching and is intended as a prototype for security assessment demonstrations.
