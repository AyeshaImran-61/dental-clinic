import re
from datetime import datetime


class AppointmentValidator:

    @staticmethod
    def validate(field: str, value: str):

        value = value.strip()

        if field == "full_name":

            if len(value) < 3:
                return False, "Please enter your full name."

            return True, value

        if field == "phone":

            pattern = r"^03\d{9}$"

            if not re.match(pattern, value):
                return (
                    False,
                    "Please enter a valid Pakistani mobile number (Example: 03001234567)."
                )

            return True, value

        if field == "date":

            try:
                appointment_date = datetime.strptime(value, "%d-%m-%Y")

                if appointment_date.date() < datetime.today().date():

                    return (
                        False,
                        "Please choose today or a future date."
                    )

                return True, value

            except Exception:

                return (
                    False,
                    "Please use DD-MM-YYYY format.\nExample: 28-07-2026"
                )

        if field == "time":

            try:

                appointment_time = datetime.strptime(
                    value,
                    "%I:%M %p"
                )

                return True, value

            except Exception:

                return (
                    False,
                    "Please use this format:\n06:00 PM"
                )

        if field == "reason":

            if len(value) < 5:

                return (
                    False,
                    "Please briefly describe your reason for visiting."
                )

            return True, value

        return True, value