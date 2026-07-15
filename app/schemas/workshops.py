from pydantic import BaseModel, Field
from typing import Optional

class WorkshopResponse(BaseModel):
    id: int
    title: str
    description: str
    maximum_participants: int
    status: str
    start_time: str

class WorkshopStruct(BaseModel):
    title: str = Field(min_length=1)
    description: str
    maximum_participants: int = Field(gt=0)
    status: Optional[str] = "OPEN"
    start_time: str
