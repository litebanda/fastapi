from database import Base
from sqlalchemy import Column, Integer, String

class Student(Base):
    __tablename__ = "students"

    usn = Column(String(20), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    