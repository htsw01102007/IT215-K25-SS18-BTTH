from pydantic import BaseModel, Field


class EnrollmentCreate(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int

    model_config = {"from_attributes": True}


class DepartmentResponse(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}


class CourseResponse(BaseModel):
    id: int
    name: str
    status: str

    model_config = {"from_attributes": True}


class StudentResponse(BaseModel):
    id: int
    full_name: str
    status: str

    model_config = {"from_attributes": True}


class StudentDetailResponse(BaseModel):
    student: StudentResponse
    department: DepartmentResponse
    courses: list[CourseResponse]

    model_config = {"from_attributes": True}