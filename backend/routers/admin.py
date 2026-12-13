from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models.user import User
from backend.models.opportunity import Opportunity
from backend.models.application import Application
from backend.models.verification import Verification
from backend.routers.auth import get_current_user

def admin_only(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admins only")
    return user

router = APIRouter(prefix="/admin", tags=["Admin"], dependencies=[Depends(admin_only)])

@router.get("/users")
def get_users(db: Session = Depends(get_db)):
    verified = {v.user_id for v in db.query(Verification).all()}
    return [
        {"id": u.id, "name": u.name, "email": u.email, "role": u.role, "verified": u.id in verified}
        for u in db.query(User).filter(User.role != "admin").all()
    ]

@router.put("/users/{user_id}/verify")
def verify_user(user_id: int, db: Session = Depends(get_db)):
    if not db.query(User).filter(User.id == user_id).first():
        raise HTTPException(status_code=404, detail="User not found")
    db.merge(Verification(user_id=user_id))
    db.commit()
    return {"message": "User verified"}

@router.delete("/opportunities/{opportunity_id}")
def remove_opportunity(opportunity_id: int, db: Session = Depends(get_db)):
    db.query(Application).filter(Application.opportunity_id == opportunity_id).delete()
    db.query(Opportunity).filter(Opportunity.id == opportunity_id).delete()
    db.commit()
    return {"message": "Opportunity removed"}
@router.put("/users/{user_id}/unverify")
def unverify_user(user_id: int, db: Session = Depends(get_db)):
    db.query(Verification).filter(Verification.user_id == user_id).delete()
    db.commit()
    return {"message": "User unverified"}    