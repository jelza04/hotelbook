from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine, Base
from app.api import auth, travel_requests, approvals
from app.models import user, travel_request, approval, booking

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="UTHBMS Prototype",
    description="University Travel and Hotel Booking Management System - Prototype API",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api")
app.include_router(travel_requests.router, prefix="/api")
app.include_router(approvals.router, prefix="/api")

@app.get("/")
def root():
    return {
        "message": "Welcome to UTHBMS Prototype API",
        "version": "0.1.0",
        "docs": "/docs"
    }

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}
