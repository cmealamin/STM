from zoneinfo import available_timezones

from repository.student_repository import StudentRepository
from model.students import Students
from schema import StudentResponse, StudentCreate, StudentUpdate


class StudentService:
    def __init__(self):
        self.repository = StudentRepository()


    def map_to_response(self, student : Students):
        average = (student.english_score+student.math_score+student.science_score)/3
        student_response = StudentResponse.model_validate(student)
        student_response.average = round(average,2)
        if average < 60:
            student_response.result= "Needs Improvement"
        elif 60 <= average <= 80:
            student_response.result= "Pass"
        else:
            student_response.result= "Excellent"

        return student_response

    def get_all_students(self):
        students = self.repository.get_all_students()
        list_of_students = []
        for student in students:
            list_of_students.append(self.map_to_response(student))
        return list_of_students

    def get_student_by_id(self, student_id:int):
        student = self.repository.get_student(student_id)
        return self.map_to_response(student)

    def add_student(self, student: StudentCreate):
        model = Students(**student.model_dump())
        db_object = self.repository.add_student(model)
        return self.map_to_response(db_object)

    def update_student(self, student_id: int, student_data: StudentUpdate):
        dict_data = student_data.model_dump(exclude_none=True)
        db_data = self.repository.update_student(student_id, dict_data)
        return self.map_to_response(db_data)

    def delete_student(self, student_id: int):
        return self.repository.delete_student(student_id)
