"""14. Write a Java program to create a class called "School" with attributes for students, teachers, and classes, 
and methods to add and remove students and teachers, and to create classes."""

class school:

        def __init__(self):
              self.__teacher=[]
              self.__student=[]
              self.__classes=[]

        def addteacher(self,teacher):
              self.__teacher.append(teacher)
              print(f"Teacher {teacher} add successfully...")     
        def removeteacher(self,teacher):
              if teacher in self.__teacher:
                     self.__teacher.remove(teacher)
                     print(f"Teacher {teacher} remove successfully...")
              else:
                     print(f"{teacher} is not in teahers...")    

        def addstudent(self,student):
               self.__student.append(student)
               print(f"Student {student} add successfully...")

        def removestudent(self,student):
             if student in  self.__student:
                    self.__student.remove(student)
                    print(f"Student{student} remove successfully...")
             else:
                    print("Student no in list...")


        def addclass(self,clas):
               self.__classes.append(clas)
               print(f"Class {clas} add successfully...")

        def removeclass(self,clas):
            if clas in self.__classes:
               self.__classes.remove(clas)
               print(f"Class {clas} remove successfully...")
            else:
                  print(f"class {clas} no in list...")

        def get(self):
              print("class :",self.__classes)
              print("student :",self.__student)
              print("teacher :",self.__teacher)

       

s=school()
s.addteacher("rohit")
s.addteacher("Mohit")
s.addteacher("aishwaraya")
s.removeteacher("Mohit")


s.addstudent("Rita")
s.addstudent("Rohan")

s.addclass("3rd")
s.addclass("1st")
s.get()