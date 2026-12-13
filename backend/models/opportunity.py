from sqlalchemy import Column, Integer, String, Text, ForeignKey
from backend.database import Base


class Opportunity(Base):
    __tablename__ = "opportunities"

    id = Column(Integer, primary_key=True, index=True)

    startup_id = Column(
        Integer,
        ForeignKey("startups.id"),
        nullable=False
    )

    title = Column(String, nullable=False)
    opportunity_type = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    required_skills = Column(String, nullable=False)
    location = Column(String, nullable=False)
    duration = Column(String, nullable=True)
    stipend = Column(String, nullable=True)