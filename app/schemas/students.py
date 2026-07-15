from pydantic import BaseModel, Field
from typing import Optional

class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: str
    status: Optional[str] = "ACTIVE"

class StudentStruct(BaseModel):
    student_code: str = Field(min_length=1)
    full_name: str
    email: str
    status: Optional[str] = "ACTIVE"