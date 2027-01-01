from fastapi import APIRouter, status
from service.student_service import StudentService
from schema import  StudentCreate, StudentUpdate


router = APIRouter(prefix="/student")

@router.get("", status_code=status.HTTP_200_OK)
def view_all_students():
    service = StudentService()
    return service.get_all_students()

@router.post("", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.add_student(student)

@router.patch("/{student_id}", status_code=status.HTTP_200_OK)
def update_student(student_id: int,student: StudentUpdate):
    service = StudentService()
    return service.update_student(student_id,student)

@router.delete("/{student_id}")
def delete_student(student_id: int):
    service = StudentService()
    return service.delete_student(student_id)

@router.get("/{student_id}", status_code=status.HTTP_200_OK)
def get_student(student_id: int):
    service = StudentService()
    return service.get_student_by_id(student_id)