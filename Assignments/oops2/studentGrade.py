"""4. Student Grade System
Problem

Create a student result management system.

Requirements

Each student should have:

roll number
name
marks in 3 subjects
______________________
Functionalities
Calculate total marks
Calculate percentage
Assign grade:
A → 90+
B → 75+
C → 50+
Fail otherwise
Track total students
______________________
Concepts Practiced
instance methods
conditional logic in classes
object-based calculations"""

class Student:
    ct=0
    def __init__(self,rollno,name,physic,Maths,Science):

            self.__rollno=rollno
            self.__name=name
            self.__physic=physic
            self.__maths=Maths
            self.__Science=Science
            self.__percent=0
            self.__grade=""
            Student.ct+=1


    def CalculateTotalMarks(self):
          sum=self.__physic+self.__maths+self.__Science
          #print(f"Total Marks :{sum}")

    def CalculatePercentage(self):
          self.__percent=(self.__physic+self.__maths+self.__Science)/3
          #print("Percentage : ",self.__percent)

          if self.__percent>90:
                self.__grade='A'
          elif self.__percent >75:
                self.__grade='B'
          elif self.__percent>50:
                self.__grade="C"
          else:
                self.__grade="Fail"

    def display(self):
          print("_"*50)
          print(f"Name : {self.__name}")
          print(f"Roll Number : {self.__rollno}")
          print(f"percentage : {self.__percent}")
          print(f"Grade obtain : {self.__grade}")

    def get(self):
          print(f"Total Number of object created is : {Student.ct}")

s1=Student(101,"gourav",76,78,79)
s1.CalculateTotalMarks()
s1.CalculatePercentage()
s1.display()

s2=Student(102,"Rohit",45,56,34)
s2.CalculateTotalMarks()
s2.CalculatePercentage()
s2.display()
print("_"*50)

s2.get()
          
          

