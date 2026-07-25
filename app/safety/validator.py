def validate_input(text: str):

    text = text.strip()

    if len(text) == 0:
        return False, "Please enter a message."

    if len(text) > 1000:
        return False, "Your message is too long."

    return True, text