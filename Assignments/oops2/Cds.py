"""10. Company Department System
Problem

Create:

Department
Employee

classes.

Requirements

Each department:

has department name
stores employee objects
____________________
Functionalities
Add employee to department
Display all employees
Calculate total department salary

_______________________
Concepts Practiced
object composition
object interaction
storing objects in lists"""


class Employee:

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

class Department:

    def __init__(self,name):
        self.__deptname=name
        self.__emp=[]

    def addEmployee(self,emp):
        self.__emp.append(emp)
        #print(emp)

    def deptSalary(self):
         salary=0
         for i in self.__emp:
            salary+=i.salary
         print("Total Salary :",salary)

    def displayall(self):
        print("_"*50)
        print(f"Department name : {self.__deptname}")
        print("EmployeeList")

        for i in self.__emp:
            print(f"[ name : {i.name}, Salary : {i.salary}]")
        print("_"*50)

e1=Employee("Gourav",45000)
e2=Employee("Rohit",50000)
e3=Employee("Ramesh",50000)

d1=Department("It")
d1.addEmployee(e1)
d1.addEmployee(e2)
d1.addEmployee(e3)
d1.displayall()
d1.deptSalary()


e4=Employee("Rahul",56000)
d2=Department("CS")
d2.addEmployee(e4)
d2.displayall()

        