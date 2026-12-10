from typing import Literal, Optional
from pydantic import BaseModel


class StudentBase(BaseModel):
    student_name: str
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    city: Optional[str] = None
    dept_id: Optional[int] = None
    admission_year: Optional[int] = None


class StudentCreate(StudentBase):
    pass


class Student(StudentBase):
    student_id: int

    class Config:
        from_attributes = True


