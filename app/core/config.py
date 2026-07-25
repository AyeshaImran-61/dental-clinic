from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

    JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")

    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60)
    )

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///clinic.db"
    )

    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")

    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


settings = Settings()

# -----------------------------
# Backward Compatibility
# -----------------------------

GEMINI_API_KEY = settings.GEMINI_API_KEY

DATABASE_URL = settings.DATABASE_URL

JWT_SECRET_KEY = settings.JWT_SECRET_KEY

JWT_ALGORITHM = settings.JWT_ALGORITHM

ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

ADMIN_USERNAME = settings.ADMIN_USERNAME

ADMIN_PASSWORD = settings.ADMIN_PASSWORD