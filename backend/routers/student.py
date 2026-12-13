
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.models.student import Student
from backend.schemas.student import StudentProfileResponse
from backend.routers.auth import get_current_user
from backend.schemas.student import SkillsUpdate

router = APIRouter(
    prefix="/students",
    tags=["Student"]
)


# View Student Profile
@router.get("/profile", response_model=StudentProfileResponse)
def get_student_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Check student role
    if current_user.role != "student":
        raise HTTPException(
            status_code=403,
            detail="Access denied. Students only."
        )

    # Find student profile
    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    return student

from backend.schemas.student import StudentProfileUpdate


# Update Student Profile
@router.put("/profile")
def update_student_profile(
    data: StudentProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != "student":
        raise HTTPException(
            status_code=403,
            detail="Students only"
        )

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student profile not found"
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return {
        "message": "Student profile updated successfully",
        "profile": {
            "degree": student.degree,
            "skills": student.skills,
            "location": student.location
        }
    }
@router.put("/skills")
def update_student_skills(
    data: SkillsUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="Students only")

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student profile not found")

    student.skills = ", ".join(data.skills)

    db.commit()
    db.refresh(student)

    return {
        "message": "Skills updated successfully",
        "skills": data.skills
    }


@router.get("/skills")
def get_student_skills(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="Students only")

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student profile not found")

    skills = [
        skill.strip()
        for skill in (student.skills or "").split(",")
        if skill.strip()
    ]

    return {"skills": skills}
    
@router.get("/dashboard")
def student_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "student":
        raise HTTPException(status_code=403, detail="Students only")

    student = db.query(Student).filter(
        Student.user_id == current_user.id
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student profile not found")

    skills = [
        skill.strip()
        for skill in (student.skills or "").split(",")
        if skill.strip()
    ]

    return {
        "student_name": current_user.name,
        "email": current_user.email,
        "degree": student.degree,
        "skills": skills,
        "location": student.location,
        "role": current_user.role
    }