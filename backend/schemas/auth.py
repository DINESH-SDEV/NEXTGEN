
from pydantic import BaseModel, Field


# Student Registration
class StudentRegister(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str
    password: str = Field(min_length=8)
    degree: str
    skills: str
    location: str


# Startup Registration
class StartupRegister(BaseModel):
    name: str
    email: str
    password: str = Field(min_length=8)
    company_name: str
    industry: str
    description: str
    website: str


# Login
class LoginRequest(BaseModel):
    email: str
    password: str


# JWT Token Response
class Token(BaseModel):
    access_token: str
    token_type: str
