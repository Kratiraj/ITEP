#  University System
# Person
# Student(Person)
# GraduateStudent(Student)

# Add thesis information.


class Person:
    def person_info(self):
        print("I am a Person")

class Student(Person):
    def student_info(self):
        print("I am a Student")

class GraduateStudent(Student):
    def thesis_info(self):
        print("Thesis Topic: Artificial Intelligence")
        print("Thesis Guide: Dr. Sharma")


obj = GraduateStudent()

obj.person_info()
obj.student_info()
obj.thesis_info()