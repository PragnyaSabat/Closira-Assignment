ESCALATION_KEYWORDS = [
    "angry",
    "complaint",
    "refund",
    "terrible",
    "frustrated",
    "medical",
    "sue",
    "manager"
]

def detect_escalation(user_message):

    lowered = user_message.lower()

    for word in ESCALATION_KEYWORDS:
        if word in lowered:
            return True, f"Detected keyword: {word}"

    return False, None