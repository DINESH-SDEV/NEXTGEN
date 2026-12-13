import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import engine, Base

# Models
from backend.models.user import User
from backend.models.student import Student
from backend.models.startup import Startup
from backend.models.opportunity import Opportunity
from backend.models.application import Application

# Routers
from backend.routers.auth import router as auth_router
from backend.routers.student import router as student_router
from backend.routers.startup import router as startup_router
from backend.routers.opportunity import router as opportunity_router
from backend.routers.application import router as application_router
from backend.routers.matching import router as matching_router
from backend.routers.admin import router as admin_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="NEXTGEN API", description="NEXTGEN Platform Backend", version="1.0.0")

# Allowed frontend addresses
origins = ["http://localhost:5173", "http://127.0.0.1:5173"]

frontend_url = os.getenv("FRONTEND_URL")
if frontend_url:
    origins.append(frontend_url.rstrip("/"))

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_router)
app.include_router(student_router)
app.include_router(startup_router)
app.include_router(opportunity_router)
app.include_router(application_router)
app.include_router(matching_router)
app.include_router(admin_router)


@app.get("/")
def home():
    return {"message": "Welcome to NEXTGEN API", "status": "Backend is running successfully"}


@app.get("/health")
def health():
    return {"status": "healthy"}