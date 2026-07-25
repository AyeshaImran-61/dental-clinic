class BookingService:

    BOOKING_KEYWORDS = [
        "book appointment",
        "appointment",
        "book",
        "schedule",
        "reserve",
        "visit doctor",
        "see doctor",
    ]

    @classmethod
    def is_booking_request(cls, question: str):
        question = question.lower()

        return any(keyword in question for keyword in cls.BOOKING_KEYWORDS)