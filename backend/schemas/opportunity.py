from pydantic import BaseModel, ConfigDict
from typing import Optional


class OpportunityCreate(BaseModel):
    title: str
    opportunity_type: str
    description: str
    required_skills: str
    location: str
    duration: Optional[str] = None
    stipend: Optional[str] = None


class OpportunityUpdate(BaseModel):
    title: Optional[str] = None
    opportunity_type: Optional[str] = None
    description: Optional[str] = None
    required_skills: Optional[str] = None
    location: Optional[str] = None
    duration: Optional[str] = None
    stipend: Optional[str] = None


class OpportunityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    startup_id: int
    title: str
    opportunity_type: str
    description: str
    required_skills: str
    location: str
    duration: Optional[str]
    stipend: Optional[str]