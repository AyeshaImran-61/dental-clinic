import time

from google.genai.errors import ServerError, ClientError
from app.core.gemini_client import client


class LLMService:

    MODELS = [
        "gemini-3.5-flash",
        "gemini-2.5-flash",
        "gemini-flash-latest",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite"
    ]

    @staticmethod
    def generate(prompt: str):

        last_error = None

        for model in LLMService.MODELS:

            try:

                print(f"Trying {model}...")

                response = client.models.generate_content(
                    model=model,
                    contents=prompt
                )

                print(f"Using {model}")

                return response.text

            except (ServerError, ClientError) as e:

                print(f"{model} failed.")

                last_error = e

                time.sleep(2)

        raise last_error