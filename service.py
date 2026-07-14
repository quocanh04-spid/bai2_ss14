from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student import StudentCreate


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student(db: Session, student_id: int):
    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


def create_student(db: Session, student: StudentCreate):
    new_student = Student(
        full_name=student.full_name,
        email=student.email,
        major=student.major,
        gpa=student.gpa
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def update_student(db: Session, student_id: int, student: StudentCreate):
    db_student = db.query(Student).filter(Student.id == student_id).first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    db_student.full_name = student.full_name
    db_student.email = student.email
    db_student.major = student.major
    db_student.gpa = student.gpa

    db.commit()
    db.refresh(db_student)

    return db_student


def delete_student(db: Session, student_id: int):
    db_student = db.query(Student).filter(Student.id == student_id).first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(db_student)
    db.commit()

    return {"message": "Student deleted successfully"}