from pydantic import BaseModel, ConfigDict


class StudentCreate(BaseModel):
    full_name: str
    email: str
    major: str
    gpa: float


class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: str
    major: str
    gpa: float

    model_config = ConfigDict(from_attributes=True)