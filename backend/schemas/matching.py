
from pydantic import BaseModel


class SkillRecommendation(BaseModel):
    skill: str
    recommendation: str


class SkillMatchResponse(BaseModel):
    opportunity_id: int
    opportunity_title: str
    matched_skills: list[str]
    missing_skills: list[str]
    match_percentage: float
    match_category: str
    learning_recommendations: list[SkillRecommendation]
