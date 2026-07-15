from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Course, Department, Enrollment, Student
from schemas import EnrollmentCreate


def get_student_detail_service(student_id: int, db: Session):
    student = db.query(Student).filter(Student.id == student_id).first()
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Sinh viên không tồn tại"
        )

    department = (
        db.query(Department).filter(Department.id == student.department_id).first()
    )

    student_courses = (
        db.query(Course)
        .join(Enrollment, Course.id == Enrollment.course_id)
        .filter(Enrollment.student_id == student_id)
        .all()
    )

    return {
        "student": student,
        "department": department,
        "courses": student_courses,
    }


def create_enrollment_service(enrollment_data: EnrollmentCreate, db: Session):
    student = db.query(Student).filter(Student.id == enrollment_data.student_id).first()
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Sinh viên không tồn tại"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sinh viên không ở trạng thái ACTIVE",
        )

    course = db.query(Course).filter(Course.id == enrollment_data.course_id).first()
    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Khóa học không tồn tại"
        )

    if course.status != "OPEN":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Khóa học không ở trạng thái OPEN",
        )

    enrollment = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == enrollment_data.student_id,
            Enrollment.course_id == enrollment_data.course_id,
        )
        .first()
    )
    if enrollment:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Sinh viên đã đăng ký khóa học này rồi",
        )

    new_enrollment = Enrollment(
        student_id=enrollment_data.student_id, course_id=enrollment_data.course_id
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment