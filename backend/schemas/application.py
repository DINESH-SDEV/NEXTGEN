
from pydantic import BaseModel, ConfigDict


class ApplicationCreate(BaseModel):
    opportunity_id: int


class ApplicationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int
    opportunity_id: int
    status: str


class ApplicationStatusUpdate(BaseModel):
    status: str

