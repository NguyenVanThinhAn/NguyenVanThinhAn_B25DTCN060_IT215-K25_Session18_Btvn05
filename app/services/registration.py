from sqlalchemy.orm import Session
from app.models.registration import RegistrationModel
from sqlalchemy.exc import IntegrityError
from datetime import datetime

def get_by_id(db: Session, reg_id: int):
    return db.query(RegistrationModel).filter(RegistrationModel.id == reg_id).first()

def get_active_by_student_and_workshop(db: Session, student_id: int, workshop_id: int):
    return db.query(RegistrationModel).filter(
        RegistrationModel.student_id == student_id,
        RegistrationModel.workshop_id == workshop_id,
        RegistrationModel.status == "ACTIVE"
    ).first()

def count_active_by_workshop(db: Session, workshop_id: int):
    return db.query(RegistrationModel).filter(
        RegistrationModel.workshop_id == workshop_id,
        RegistrationModel.status == "ACTIVE"
    ).count()

def add(db: Session, new_reg: dict):
    reg_item = RegistrationModel(
        student_id=new_reg["student_id"],
        workshop_id=new_reg["workshop_id"],
        registered_at=datetime.now().isoformat(),
        status="ACTIVE"
    )
    db.add(reg_item)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    
    db.refresh(reg_item)
    return reg_item

def cancel(db: Session, reg_id: int):
    reg_item = get_by_id(db, reg_id)
    if reg_item:
        reg_item.status = "CANCELLED"
        db.commit()
        db.refresh(reg_item)
    return reg_item
