
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database import get_db
from backend.models.user import User
from backend.models.student import Student
from backend.models.opportunity import Opportunity

from backend.routers.auth import get_current_user

from backend.ai.skill_matcher import (
    calculate_skill_match,
    generate_skill_recommendations
)

from backend.schemas.matching import SkillMatchResponse


router = APIRouter(
    prefix="/matching",
    tags=["AI Matching"]
)


@router.get(
    "/opportunities",
    response_model=list[SkillMatchResponse]
)
def get_matched_opportunities(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "student":
        raise HTTPException(
            status_code=403,
            detail="Only students can use AI matching"
        )

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    if not student.skills:
        raise HTTPException(
            status_code=400,
            detail="Please add your skills first"
        )

    opportunities = db.query(Opportunity).all()

    results = []

    for opportunity in opportunities:

        match = calculate_skill_match(
            student.skills,
            opportunity.required_skills
        )

        results.append({
            "opportunity_id": opportunity.id,
            "opportunity_title": opportunity.title,
            "matched_skills": match["matched_skills"],
            "missing_skills": match["missing_skills"],
            "match_percentage": match["match_percentage"],
            "match_category": match["match_category"],
            "learning_recommendations": generate_skill_recommendations(
                match["missing_skills"]
            )
        })

    results.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return results
