from sqlalchemy.orm import Session
from app.models.student import StudentModel
from app.models.registration import RegistrationModel
from sqlalchemy.exc import IntegrityError

def get(db: Session,skip: int = 0, limit: int = 10):
    get_result = db.query(StudentModel).offset(skip).limit(limit).all()
    return get_result

def get_by_id(db: Session, student_id: int):
    return db.query(StudentModel).filter(StudentModel.id == student_id).first()

def get_workshops(db: Session, student_id: int):
    regs = db.query(RegistrationModel).filter(RegistrationModel.student_id == student_id, RegistrationModel.status == "ACTIVE").all()
    return [reg.workshop for reg in regs if reg.workshop]

def add(db: Session, new_student: dict):
    new_student = StudentModel(
        student_code=new_student["student_code"],
        full_name=new_student["full_name"],
        email=new_student["email"],
        status=new_student.get("status", "ACTIVE")
    )
    db.add(new_student)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    
    db.refresh(new_student)
    return new_student