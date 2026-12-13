
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

# Student Profile Update Schema
class StudentProfileUpdate(BaseModel):

    degree: Optional[str] = None
    skills: Optional[str] = None
    location: Optional[str] = None


# Student Profile Response Schema
class StudentProfileResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    degree: Optional[str]
    skills: Optional[str]
    location: Optional[str]

class SkillsUpdate(BaseModel):
    skills: list[str] = Field(min_length=1)

    