from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    usn: str = Field(..., min_length=3, max_length=20)
    name: str = Field(..., min_length=1, max_length=100)
    age: int = Field(..., ge=1, le=120)
    email: EmailStr


class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = Field(default=None, ge=1, le=120)
    email: EmailStr | None = None


class StudentResponse(BaseModel):
    usn: str
    name: str
    age: int
    email: EmailStr

    class Config:
        from_attributes = True


class PaginatedStudents(BaseModel):
    total: int
    skip: int
    limit: int
    students: list[StudentResponse]