from sqlalchemy import Column, Integer, String
from .database import Base

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    case_number = Column(String, unique=True, index=True)
    description = Column(String)
    status = Column(String, default="pending")