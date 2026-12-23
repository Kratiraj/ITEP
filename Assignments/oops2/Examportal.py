"""13. Exam Portal
Problem

Create exam management system.

Requirements

Each exam object:

exam name
total marks
passing marks
____________
Functionalities
Check pass/fail
Calculate grade
_____________________
Maintain total exams conducted"""

class Examsystem:
    ct=0
    def __init__(self,name,total,passing):
        self.__name=name
        self.__total=total
        self.__passingmark=passing
        self.__grade=""
        Examsystem.ct+=1

    def check(self):
        if self.__total>=self.__passingmark:
            print("PASS")
        else:
            print("FAIL")

    def calculategrade(self):
        if self.__total>90:
            self.__grade="A"   
        elif self.__total>75:
            self.__grade="B"    
        elif self.__grade>60:
            self.__grade="C"
        elif self.__grade>45:
            self.__grade="D"
        else:
            self.__grade="F"

    def display(self):
        print(f"Exam Name :{self.__name}")
        print(f"Total marks :{self.__total}")
        print(f"Passing Mark :{self.__passingmark}")
        print(f"Grade :{self.__grade}")

    @classmethod
    def maintainExamObj(cls):
        print("No of Exam :",cls.ct)


exam=Examsystem("IBPS",92,33)
exam.check()
exam.calculategrade()
exam.display()
print("_"*50)

exam1=Examsystem("Scc",83,83)
exam1.check()
exam1.calculategrade()
exam.display()
print("_"*50)

Examsystem.maintainExamObj()