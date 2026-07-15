from pydantic import BaseModel
from typing import Optional

class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: str
    status: str

class RegistrationStruct(BaseModel):
    student_id: int
    workshop_id: int
