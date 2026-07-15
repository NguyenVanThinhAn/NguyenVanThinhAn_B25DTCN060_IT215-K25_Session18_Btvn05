from app.database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship

class StudentModel(Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key=True,autoincrement=True)
    student_code = Column(String(50),unique=True,nullable=False)
    full_name = Column(String(100),nullable=False)
    email = Column(String(50),nullable=False)
    status = Column(String(50),nullable=False,default="ACTIVE")
    
    registration = relationship("RegistrationModel", back_populates="student")