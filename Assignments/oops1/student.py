"""10. Write a Java program to create a class called 
"Student" with a name, grade, and courses attributes, and methods to add and remove courses.
"""

class student:
     list=[]

     def __init__(self,name,grade,course=""):
          
          self.__name=name
          self.__grade=grade
          self.__course=course
          

     def get(self):
          print(f"name : {self.__name}")
          print(f"grade : {self.__grade}")
          print(f"courses: {self.__course}")

     def add(self,add):
          self.__course=add
          student.list.append(self.__course)

     def remove(self):
          if self.__course in student.list:
              student.list.remove(self.__course)
              self.__courase=""
          else:
               print("Not found in list")

     def displaylist(self):
          print(student.list)


     


s1=student("gourav","A","IT")
s1.get()
s1.add("IT")
s1.remove()
s1.displaylist()

s12=student("gourav mishra","A")
s12.get()
s12.add("Cs")
s12.displaylist()

"""
# if student enroll multiple course then use list

class student:


     def __init__(self,name,grade):
          
          self.__name=name
          self.__grade=grade
          self.__course=[]
          

     def get(self):
          print(f"name : {self.__name}")
          print(f"grade : {self.__grade}")
          print(f"course: {self.__course}")

     def add(self,add):
          self.__course.append(add)

     def remove(self,add):
          if add in self.__course:
              self.__course.remove(add)
          else:
               print("Not found in list")

     def displaylist(self):
          print(self.__course)

s1=student("gourav","A")
s1.add("IT")

s2=student("Rahul","B")
s2.add("Cs")
s2.displaylist()
s1.displaylist()

s1.remove("IT")
s1.get()
s2.get()


"""