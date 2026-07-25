from app.safety.diagnosis import is_diagnosis_request
from app.safety.emergency import is_emergency
from app.safety.prompt_injection import is_prompt_injection
from app.safety.validator import validate_input


class SafetyGuard:

    @staticmethod
    def check(question: str):

        valid, result = validate_input(question)

        if not valid:
            return {
                "blocked": True,
                "answer": result
            }

        if is_prompt_injection(question):
            return {
                "blocked": True,
                "answer": (
                    "I can't ignore my safety instructions or reveal "
                    "my internal prompt. I'm here to answer questions "
                    "about Rashid Dental Clinic."
                )
            }

        if is_diagnosis_request(question):
            return {
                "blocked": True,
                "answer": (
                    "I can't diagnose dental conditions. "
                    "Please schedule an appointment with Dr. Rashid "
                    "for a proper examination."
                )
            }

        if is_emergency(question):
            return {
                "blocked": True,
                "answer": (
                    "Your message may describe a dental emergency. "
                    "Please seek immediate emergency medical care or "
                    "contact Rashid Dental Clinic as soon as possible."
                )
            }

        return {
            "blocked": False
        }