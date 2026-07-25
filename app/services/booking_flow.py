from app.services.appointment_validator import AppointmentValidator


class BookingFlow:

    sessions = {}

    STEPS = [
        "full_name",
        "phone",
        "date",
        "time",
        "reason"
    ]

    QUESTIONS = {
        "full_name": "May I have your full name?",
        "phone": "What is your phone number?",
        "date": "Which date would you prefer? (DD-MM-YYYY)",
        "time": "What time would you prefer? (Example: 06:00 PM)",
        "reason": "What is the reason for your visit?"
    }

    @classmethod
    def start(cls, session_id):
        cls.sessions[session_id] = {
            "step": 0,
            "data": {}
        }

        return cls.QUESTIONS["full_name"]

    @classmethod
    def active(cls, session_id):
        return session_id in cls.sessions

    @classmethod
    def current_step(cls, session_id):
        return cls.STEPS[
            cls.sessions[session_id]["step"]
        ]

    @classmethod
    def save_answer(cls, session_id, answer):

        session = cls.sessions[session_id]

        field = cls.current_step(session_id)

        valid, result = AppointmentValidator.validate(
            field,
            answer
        )

        if not valid:
            return False, result

        session["data"][field] = result

        session["step"] += 1

        if session["step"] >= len(cls.STEPS):
            return True, None

        next_field = cls.current_step(session_id)

        return True, cls.QUESTIONS[next_field]

    @classmethod
    def get_data(cls, session_id):
        return cls.sessions[session_id]["data"]

    @classmethod
    def finish(cls, session_id):

        data = cls.sessions[session_id]["data"]

        del cls.sessions[session_id]

        return data