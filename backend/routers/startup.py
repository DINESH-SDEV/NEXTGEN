from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.models.startup import Startup
from backend.schemas.startup import StartupProfileResponse
from backend.routers.auth import get_current_user
from backend.schemas.startup import StartupProfileUpdate
router = APIRouter(prefix="/startups", tags=["Startup"])


@router.get("/profile", response_model=StartupProfileResponse)
def get_startup_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Access denied. Startups only."
        )

    startup = db.query(Startup).filter(
        Startup.user_id == current_user.id
    ).first()

    if not startup:
        raise HTTPException(
            status_code=404,
            detail="Startup profile not found"
        )

    return startup
@router.put("/profile")
def update_startup_profile(
    data: StartupProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(status_code=403, detail="Startups only")

    startup = db.query(Startup).filter(
        Startup.user_id == current_user.id
    ).first()

    if not startup:
        raise HTTPException(
            status_code=404,
            detail="Startup profile not found"
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(startup, key, value)

    db.commit()
    db.refresh(startup)

    return {
        "message": "Startup profile updated successfully",
        "profile": {
            "company_name": startup.company_name,
            "industry": startup.industry,
            "description": startup.description,
            "website": startup.website
        }
    }    
@router.get("/dashboard")
def startup_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Startups only"
        )

    startup = db.query(Startup).filter(
        Startup.user_id == current_user.id
    ).first()

    if not startup:
        raise HTTPException(
            status_code=404,
            detail="Startup profile not found"
        )

    return {
        "startup_name": current_user.name,
        "email": current_user.email,
        "company_name": startup.company_name,
        "industry": startup.industry,
        "description": startup.description,
        "website": startup.website,
        "role": current_user.role
    }    