from fastapi import FastAPI

app = FastAPI(
    title="Rashid Dental AI Assistant",
    description="AI-powered dental clinic assistant with RAG",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Rashid Dental AI Assistant API is running."
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }