#  Write a Java program to create a class called "Student" with a name, grade, and courses attributes, and methods to add and remove courses.
class Student:
    def __init__(self,name,grade,courses):
        self.__name = name
        self.__grade = grade
        self.__courses = courses
    
    def add_course(self,course):
        self.__courses.append(course)
    
    def remove_course(self,course):
        self.__courses.remove(course)
    
    def display(self):
        print("Name: ",self.__name)
        print("Grade: ",self.__grade)
        print("Courses: ",self.__courses)


stu = Student()