from pydantic import BaseModel, Field, EmailStr
from typing import Annotated, Optional

class StudentCreate(BaseModel):
    usn: int
    name: Annotated[str, Field(min_length=5, max_length=35, description='student name')]
    age: Annotated[int, Field(gt=0, lt=120, description='age of student')]
    email: EmailStr


class StudentUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    email: Annotated[Optional[EmailStr], Field(default=None)]

class StudentResponse(BaseModel):
    usn: int
    name: str
    age: int
    email: EmailStr

    class Config:
        from_attributes = True