from sqlalchemy.orm import Session
from sqlalchemy import func
import model
import schemas


def create_student(db: Session, student: schemas.StudentCreate):
    max_id = db.query(func.max(model.Student.student_id)).scalar()
    next_id = (max_id or 0) + 1

    db_student = model.Student(
        student_id=next_id,
        student_name=student.student_name,
        gender=student.gender,
        city=student.city,
        dept_id=student.dept_id,
        admission_year=student.admission_year,
    )
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def get_student(db: Session, student_id: int):
    return (
        db.query(model.Student)
        .filter(model.Student.student_id == student_id)
        .first()
    )


def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(model.Student).offset(skip).limit(limit).all()


def update_student(db: Session, student_id: int, student: schemas.StudentCreate):
    db_student = (
        db.query(model.Student)
        .filter(model.Student.student_id == student_id)
        .first()
    )
    if db_student:
        db_student.student_name = student.student_name
        db_student.gender = student.gender
        db_student.city = student.city
        db_student.dept_id = student.dept_id
        db_student.admission_year = student.admission_year
        db.commit()
        db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = (
        db.query(model.Student)
        .filter(model.Student.student_id == student_id)
        .first()
    )
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student
