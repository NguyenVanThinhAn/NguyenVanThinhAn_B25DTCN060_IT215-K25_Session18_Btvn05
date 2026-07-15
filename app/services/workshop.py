from sqlalchemy.orm import Session,joinedload
from app.models.workshop import WorkshopModel
from app.models.registration import RegistrationModel
from sqlalchemy.exc import IntegrityError

def get(db: Session,skip: int = 0, limit: int = 10):
    get_result = db.query(WorkshopModel).offset(skip).limit(limit).all()
    return get_result

def get_by_id(db: Session, workshop_id: int):
    return db.query(WorkshopModel).filter(WorkshopModel.id == workshop_id).first()

def get_students(db: Session, workshop_id: int):
    regs = db.query(RegistrationModel).filter(RegistrationModel.workshop_id == workshop_id, RegistrationModel.status == "ACTIVE").all()
    return [reg.student for reg in regs if reg.student]

def add(db: Session, new_student: dict):
    new_student = WorkshopModel(
        title=new_student["title"],
        description=new_student["description"],
        maximum_participants=new_student["maximum_participants"],
        status=new_student.get("status", "OPEN"),
        start_time=new_student["start_time"]
    )
    db.add(new_student)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    
    db.refresh(new_student)
    return new_student
