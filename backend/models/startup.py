
from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database import Base


class Startup(Base):
    __tablename__ = "startups"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    company_name = Column(String(150))
    industry = Column(String(100))
    description = Column(String(1000))
    website = Column(String(255))
