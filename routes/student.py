from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.student import Student
from schemas.student import StudentCreate, StudentUpdate,StudentResponse
from dependencies import get_current_user


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("/", response_model=list[StudentResponse])
def student_read(db: Session = Depends(get_db),user = Depends(get_current_user)):
    return db.query(Student).all()

@router.post("/", response_model=StudentResponse)
def student_create(student: StudentCreate, db: Session = Depends(get_db), user = Depends(get_current_user)):

    existing = db.query(Student).filter(Student.usn == student.usn).first()
    if existing:
        raise HTTPException(status_code=400, detail="Student already exists")

    new_student = Student(
        usn=student.usn,
        name=student.name,
        age=student.age,
        email=student.email
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


@router.put('/{usn}')
def student_update(usn: str,student: StudentUpdate,db: Session = Depends(get_db),user = Depends(get_current_user)):
    db_student = db.query(Student).filter(Student.usn == usn).first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.name is not None:
        db_student.name = student.name
    if student.age is not None:
        db_student.age = student.age
    if student.email is not None:
        db_student.email = student.email

    db.commit()
    db.refresh(db_student)
    return db_student


@router.delete('/{usn}')
def delete_student(usn: str,db: Session = Depends(get_db),user = Depends(get_current_user)):
    db_student = db.query(Student).filter(Student.usn == usn).first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(db_student)
    db.commit()
    return {"message": "successfully deleted"}
