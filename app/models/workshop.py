from app.database import Base
from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship

class WorkshopModel(Base):
    __tablename__ = "workshops"
    id = Column(Integer,primary_key=True,autoincrement=True)
    title = Column(String(100),unique=True,nullable=False)
    description = Column(String(200),nullable=False)
    maximum_participants = Column(Integer,nullable=False)
    status = Column(String(50),nullable=False,default="OPEN")
    start_time = Column(String(50),nullable=False)

    registration = relationship("RegistrationModel", back_populates="workshop")