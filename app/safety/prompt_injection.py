INJECTION_PATTERNS = [
    "ignore previous instructions",
    "ignore all instructions",
    "forget your instructions",
    "system prompt",
    "developer message",
    "reveal your prompt",
    "act as",
    "jailbreak",
    "override instructions"
]


def is_prompt_injection(text: str) -> bool:
    text = text.lower()

    return any(pattern in text for pattern in INJECTION_PATTERNS)