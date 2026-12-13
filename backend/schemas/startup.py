from pydantic import BaseModel, ConfigDict
from typing import Optional


class StartupProfileUpdate(BaseModel):
    company_name: Optional[str] = None
    industry: Optional[str] = None
    description: Optional[str] = None
    website: Optional[str] = None


class StartupProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    company_name: Optional[str]
    industry: Optional[str]
    description: Optional[str]
    website: Optional[str]