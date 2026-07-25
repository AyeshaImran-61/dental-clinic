from fastapi import FastAPI
from app.api.chat import router as chat_router
from app.api.appointments import router as appointment_router
from app.database.database import Base, engine
from app.database import models
from app.api.admin import router as admin_router
from app.api.auth import router as auth_router
from app.api.dashboard import router as dashboard_router
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler
from fastapi.middleware.cors import CORSMiddleware

from app.core.rate_limit import limiter

app = FastAPI(
    title="Rashid Dental AI Assistant",
    description="AI-powered dental clinic assistant with RAG",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(SlowAPIMiddleware)

Base.metadata.create_all(bind=engine)
app.include_router(chat_router)
app.include_router(appointment_router)
app.include_router(admin_router)
app.include_router(auth_router)
app.include_router(dashboard_router)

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
    