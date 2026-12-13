
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.models.student import Student
from backend.models.opportunity import Opportunity
from backend.models.application import Application
from backend.models.startup import Startup
from backend.schemas.application import ApplicationStatusUpdate
from backend.schemas.application import (
    ApplicationCreate,
    ApplicationResponse
)
from backend.routers.auth import get_current_user

router = APIRouter(
    prefix="/applications",
    tags=["Applications"]
)


# Student applies for an opportunity
@router.post("/", response_model=ApplicationResponse)
def apply_for_opportunity(
    data: ApplicationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "student":
        raise HTTPException(
            status_code=403,
            detail="Only students can apply"
        )

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    opportunity = db.query(Opportunity).filter(
        Opportunity.id == data.opportunity_id
    ).first()

    if not opportunity:
        raise HTTPException(
            status_code=404,
            detail="Opportunity not found"
        )

    existing_application = db.query(Application).filter(
        Application.student_id == student.id,
        Application.opportunity_id == opportunity.id
    ).first()

    if existing_application:
        raise HTTPException(
            status_code=400,
            detail="You have already applied for this opportunity"
        )

    application = Application(
        student_id=student.id,
        opportunity_id=opportunity.id
    )

    db.add(application)
    db.commit()
    db.refresh(application)

    return application

# Student views their own applications
@router.get("/my-applications", response_model=list[ApplicationResponse])
def get_my_applications(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "student":
        raise HTTPException(
            status_code=403,
            detail="Only students can view their applications"
        )

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    applications = db.query(Application).filter(
        Application.student_id == student.id
    ).all()

    return applications

# Startup views applicants for its opportunity
@router.get(
    "/opportunity/{opportunity_id}/applicants",
    response_model=list[ApplicationResponse]
)
def get_opportunity_applicants(
    opportunity_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Only startups can view applicants"
        )

    startup = db.query(Startup).filter(
        Startup.user_id == current_user.id
    ).first()

    if not startup:
        raise HTTPException(
            status_code=404,
            detail="Startup profile not found"
        )

    opportunity = db.query(Opportunity).filter(
        Opportunity.id == opportunity_id,
        Opportunity.startup_id == startup.id
    ).first()

    if not opportunity:
        raise HTTPException(
            status_code=404,
            detail="Opportunity not found or access denied"
        )

    applications = db.query(Application).filter(
        Application.opportunity_id == opportunity_id
    ).all()

    return applications

# Startup updates application status
@router.put("/{application_id}/status")
def update_application_status(
    application_id: int,
    data: ApplicationStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Only startups can update application status"
        )

    startup = db.query(Startup).filter(
        Startup.user_id == current_user.id
    ).first()

    if not startup:
        raise HTTPException(
            status_code=404,
            detail="Startup profile not found"
        )

    application = db.query(Application).filter(
        Application.id == application_id
    ).first()

    if not application:
        raise HTTPException(
            status_code=404,
            detail="Application not found"
        )

    opportunity = db.query(Opportunity).filter(
        Opportunity.id == application.opportunity_id,
        Opportunity.startup_id == startup.id
    ).first()

    if not opportunity:
        raise HTTPException(
            status_code=403,
            detail="You cannot update this application"
        )

    allowed_statuses = [
        "Pending",
        "Shortlisted",
        "Selected",
        "Rejected"
    ]

    if data.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid application status"
        )

    application.status = data.status

    db.commit()
    db.refresh(application)

    return {
        "message": "Application status updated successfully",
        "application_id": application.id,
        "status": application.status
    }
