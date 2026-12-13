from sqlalchemy import Column, Integer
from backend.database import Base

class Verification(Base):
    __tablename__ = "verifications"
    user_id = Column(Integer, primary_key=True)