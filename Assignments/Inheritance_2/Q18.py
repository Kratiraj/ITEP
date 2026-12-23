# 18. Report Card Generator
# Problem Statement

# Different grading systems exist.

# Create:

# abstract class Student

# Child:

# SchoolStudent
# CollegeStudent

# Each generates grades differently.
from abc import ABC , abstractmethod


class Student(ABC):
    def __init__(self,name,marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    
    @abstractmethod

    def grade(self):
        pass


class SchoolStudent(Student):
    def grade(self):
        print(f"Stuent marks : {self.get_marks()}")

        if self.get_marks()>80:
            print("Grade A")
        elif self.get_marks()>60 and self.get_marks()<80:
            print("Grade B")
        else:
            print("Grade F")

class CollegeStudent(Student):
    def grade(self):
        print(f"Stuent marks : {self.get_marks()}")

        if self.get_marks()>80:
            print("Grade A")
        elif self.get_marks()>60 and self.get_marks()<80:
            print("Grade B")
        else:
            print("Grade F")


print("-------------Report Card OF Student-------")
print("1.School Student Card")
print("2.College Student Card")


obj = None
choice = int(input("Number : "))


name = input("Name : ")
marks = int(input("Marks : "))

if choice == 1:
    obj = SchoolStudent(name,marks)
elif choice == 2:
    obj = CollegeStudent(name,marks)

obj.grade()



