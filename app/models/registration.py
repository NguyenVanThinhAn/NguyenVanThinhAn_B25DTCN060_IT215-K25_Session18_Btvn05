from app.database import Base
from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship

class RegistrationModel(Base):
    __tablename__ = "registrations"

    id = Column(Integer,primary_key=True,autoincrement=True)
    student_id = Column(Integer,ForeignKey("students.id"),nullable=False)
    workshop_id = Column(Integer,ForeignKey("workshops.id"),nullable=False)
    registered_at = Column(String(50),nullable=False)
    status = Column(String(50),nullable=False,default="ACTIVE")

    student = relationship("StudentModel", back_populates="registration")
    workshop = relationship("WorkshopModel", back_populates="registration")