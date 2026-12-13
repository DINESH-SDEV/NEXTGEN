
from sqlalchemy import Column, Integer, String, ForeignKey
from backend.database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    degree = Column(String(100))
    skills = Column(String(500))
    location = Column(String(100))
