"""
1. Employee Management System
Problem

Create an Employee class to manage employee details.

Requirements

Each employee should have:

employee id
name
department
salary
Functionalities
Display employee details
Increase salary by percentage
Count total employees created using a class variable

Create employee object from a string:

"101-Rahul-IT-50000"

using a class method.

Concepts Practiced
constructor
instance variables
class variables
class method
instance methods
"""

class Employee:
    __count=0

    def __init__(self,id,name,department,salary):
        Employee.__count+=1

        self.__id=id
        self.__name=name
        self.__department=department
        self.__salary=salary

    def display(self):
        print("_"*50)
        print(f"name :{self.__name}")
        print(f"id : {self.__id}")
        print(f"department : {self.__department}")
        print(f"salary : {self.__salary}")

    def IncreaseSalary(self):
        self.__salary+=(self.__salary*10)/100
        print(f"Increse salary is:{self.__salary}")


    @classmethod
    def employee(cls,string):
        id,name,department,salary=string.split("-")
        ew=Employee(id,name,department,salary)
        return ew

    @classmethod
    def get(cls):
        print("_"*50)
        print(f"No of object created:{Employee.__count}")



e1=Employee.employee("104-Gourav-CTA-45000")
e1.display()

e2=Employee("102","Rohit","CS",40000)
e2.display()
e2.IncreaseSalary()

Employee.get()
