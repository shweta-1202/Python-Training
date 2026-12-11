from sqlalchemy import Column, Integer, String
from database import Base


class Student(Base):
    __tablename__ = "university_db"

    student_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_name = Column(String(100), nullable=False)
    gender = Column(String(20))
    city = Column(String(100))
    dept_id = Column(Integer)
    admission_year = Column(Integer)

