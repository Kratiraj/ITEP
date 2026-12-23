# 4. Student Management

# Base class Person.

# Derived:

# Student
# Teacher

# Add role-specific methods.

class person:
    pass

class Student(person):
    def student_detail(self):
        std_name = input("Student Name : ")
        std_age  = int(input("Student Age : "))
        std_rollno = int(input("Student RollNo : "))
        std_course = input("Student Course : ")

        print(f"Student Details \nStudent name = {std_name}\nStudent age = {std_age}\nStudent rollno = {std_rollno}\nStudent course = {std_course}")

class Teacher(person):
    def teacher_detail(self):
        teacher_name = input("Teacher name : ")
        teacher_age = int(input("Teacher age : "))
        teacher_sub = input("Teacher subject : ")

        print(f"Teacher Details\nTeacher Name = {teacher_name}\nTeacher Age = {teacher_age}\nTeacher Subject = {teacher_sub}")


stu = Student()
stu.student_detail()

print("-"*50)

tech = Teacher()
tech.teacher_detail()
