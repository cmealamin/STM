from database import SessionLocal
from model.students import Students
class StudentRepository:
    def __init__(self):
        self.connection = SessionLocal()

    def add_student(self,student: Students):
        self.connection.add(student)
        self.connection.commit()
        self.connection.refresh(student)
        return student

    def get_student(self,student_id: int):
        return self.connection.query(Students).filter(Students.id == student_id).first()

    def get_all_students(self):
        return self.connection.query(Students).all()

    def delete_student(self,student_id: int):
        student = self.connection.query(Students).filter(Students.id == student_id).first()
        if student:
            self.connection.delete(student)
            self.connection.commit()
            return "Deleted Successfully"
        else:
            return "Student not found"

    def update_student(self,student_id: int, student_data: dict):
        student = self.connection.query(Students).filter(Students.id == student_id).first()
        if student:
            for key, value in student_data.items():
                setattr(student, key, value)
            self.connection.commit()
            self.connection.refresh(student)
            return student
        else:
            return "Student not found"

