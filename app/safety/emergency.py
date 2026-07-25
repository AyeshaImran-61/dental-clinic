EMERGENCY_KEYWORDS = [
    "severe bleeding",
    "uncontrolled bleeding",
    "can't breathe",
    "difficulty breathing",
    "face swelling",
    "jaw swelling",
    "accident",
    "trauma",
    "knocked out tooth",
    "broken jaw",
    "medical emergency"
]


def is_emergency(text: str) -> bool:
    text = text.lower()

    return any(keyword in text for keyword in EMERGENCY_KEYWORDS)