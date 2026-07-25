DIAGNOSIS_KEYWORDS = [
    "diagnose",
    "diagnosis",
    "disease",
    "infection",
    "cavity",
    "gum disease",
    "tooth pain",
    "swelling",
    "bleeding",
    "abscess",
    "symptoms",
    "what disease",
    "what is wrong with my tooth"
]


def is_diagnosis_request(text: str) -> bool:
    text = text.lower()

    return any(keyword in text for keyword in DIAGNOSIS_KEYWORDS)