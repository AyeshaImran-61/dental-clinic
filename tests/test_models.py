from app.core.gemini_client import client

print("\nAvailable Models:\n")

for model in client.models.list():
    print(model.name)