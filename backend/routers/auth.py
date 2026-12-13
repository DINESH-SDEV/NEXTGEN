from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.models.student import Student
from backend.models.startup import Startup
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from backend.schemas.auth import (
    StudentRegister,
    StartupRegister,
    LoginRequest,
    Token
)

from backend.security import (
    hash_password,
    verify_password,
    create_access_token,
    verify_token
)

router = APIRouter(prefix="/auth", tags=["Authentication"])


# Student Registration
@router.post("/student/register")
def register_student(
    data: StudentRegister,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        name=data.name,
        email=data.email,
        hashed_password=hash_password(data.password),
        role="student"
    )

    db.add(new_user)
    db.flush()

    new_student = Student(
        user_id=new_user.id,
        degree=data.degree,
        skills=data.skills,
        location=data.location
    )

    db.add(new_student)
    db.commit()

    return {
        "message": "Student registered successfully"
    }


# Startup Registration
@router.post("/startup/register")
def register_startup(
    data: StartupRegister,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        name=data.name,
        email=data.email,
        hashed_password=hash_password(data.password),
        role="startup"
    )

    db.add(new_user)
    db.flush()

    new_startup = Startup(
        user_id=new_user.id,
        company_name=data.company_name,
        industry=data.industry,
        description=data.description,
        website=data.website
    )

    db.add(new_startup)
    db.commit()

    return {
        "message": "Startup registered successfully"
    }


from backend.schemas.auth import LoginRequest, Token
from backend.security import verify_password, create_access_token


# Login API
@router.post("/login", response_model=Token)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db)
):

    # Find user by email
    user = db.query(User).filter(
        User.email == data.email
    ).first()

    # Check user exists
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(
        data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    # Generate JWT token
    access_token = create_access_token(
        data={
            "sub": str(user.id),
            "role": user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# JWT Authentication
security = HTTPBearer()


# Get Current Authenticated User
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    payload = verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user_id = payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )

    user = db.query(User).filter(
        User.id == int(user_id)
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


# Protected Profile API
@router.get("/me")
def get_my_profile(
    current_user: User = Depends(get_current_user)
):

    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role,
        "message": "Authenticated successfully"
    }
