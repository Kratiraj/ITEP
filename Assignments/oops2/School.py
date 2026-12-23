"""18. School Classroom System
Problem

Create classroom system.

Requirements

Classroom should:

maintain student objects
maintain class teacher
====================
Functionalities
Add student
Remove student
Display class strength
Concepts Practiced
object aggregation
collections of objects"""


class Student:

    def __init__(self,id,name):
        self.__id=id
        self.name=name

class Teacher:

    def __init__(self,id,name):
        self.__id=id
        self.name=name


class classroom:

    def __init__(self,classroom,teacher):

        self.__classroom=classroom
        self.__teacher=teacher
        self.__student=[]

    def Addstudent(self,t):
        self.__student.append(t)
        print("Student add to classroom...")

    def Removestudent(self,t):
        if t in self.__student:
            self.__student.remove(t)
            print("Student is Remove Successfully...")
        else:
            print("Student is not Remove to list or not present to list...")

    def display(self):
        ct=0
        print("_"*50)
        print("class : ",self.__classroom)
        print("Teacher : ",self.__teacher.name)
        print("Students are :[",end="")
        for i in self.__student:
            ct+=1
            print(i.name,end=" ")
        print("]")
        print("Count strength : ",ct)

s1=Student(1,"Gourav")
s2=Student(2,"Chirag")
s3=Student(3,"Rahul")

t1=Teacher(101,"Mohit verma")

c1=classroom("10A",t1)
c1.Addstudent(s1)
c1.Addstudent(s2)
c1.Addstudent(s3)
c1.display()

c1.Removestudent(s1)
c1.display()
        
        
