from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.models.startup import Startup
from backend.models.opportunity import Opportunity
from backend.schemas.opportunity import OpportunityCreate
from backend.routers.auth import get_current_user
from backend.schemas.opportunity import OpportunityResponse
from backend.schemas.opportunity import OpportunityUpdate
router = APIRouter(
    prefix="/opportunities",
    tags=["Opportunities"]
)


@router.post("/", status_code=201)
def create_opportunity(
    data: OpportunityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Only startups can create opportunities"
        )

    startup = db.query(Startup).filter(
        Startup.user_id == current_user.id
    ).first()

    if not startup:
        raise HTTPException(
            status_code=404,
            detail="Startup profile not found"
        )

    opportunity = Opportunity(
        startup_id=startup.id,
        **data.model_dump()
    )

    db.add(opportunity)
    db.commit()
    db.refresh(opportunity)

    return {
        "message": "Opportunity created successfully",
        "opportunity": {
            "id": opportunity.id,
            "title": opportunity.title,
            "opportunity_type": opportunity.opportunity_type,
            "description": opportunity.description,
            "required_skills": opportunity.required_skills,
            "location": opportunity.location,
            "duration": opportunity.duration,
            "stipend": opportunity.stipend
        }
    }
@router.get("/", response_model=list[OpportunityResponse])
def get_all_opportunities(
    db: Session = Depends(get_db)
):
    opportunities = db.query(Opportunity).all()

    return opportunities
@router.put("/{opportunity_id}")
def update_opportunity(
    opportunity_id: int,
    data: OpportunityUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Only startups can update opportunities"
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
            detail="Opportunity not found"
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(opportunity, key, value)

    db.commit()
    db.refresh(opportunity)

    return {
        "message": "Opportunity updated successfully",
        "opportunity_id": opportunity.id,
        "title": opportunity.title,
        "description": opportunity.description
    }
@router.delete("/{opportunity_id}")
def delete_opportunity(
    opportunity_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "startup":
        raise HTTPException(
            status_code=403,
            detail="Only startups can delete opportunities"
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
            detail="Opportunity not found"
        )

    db.delete(opportunity)
    db.commit()

    return {
        "message": "Opportunity deleted successfully",
        "opportunity_id": opportunity_id
    }