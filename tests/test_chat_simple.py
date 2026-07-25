from app.core.gemini_client import client

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents="Hello"
    )

    print(response.text)

except Exception as e:
    print(type(e).__name__)
    print(e)