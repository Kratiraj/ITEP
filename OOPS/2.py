# Java OOP Exercises (using Setters)
# Employee Record System
# Create a class Employee with private fields: id, name, and salary.
# Use setter methods to assign values. Add a method to display employee details.

class employee:

    def __init__(self,id,name,salary):
        self.__id=id
        self.__name=name
        self.__salary = salary
    
    def set_id(self,id):
        self.__id = id

    def set_name(self,name):
        self.__name = name

    def set_salary(self,salary):
        self.__salary = salary


    def display(self):
        print(f"{self.__id}\n{self.__name}\n{self.__salary}")


emp = employee(101,"Raj",12500)
emp.display()
print("="*50)
emp.set_id(100)
emp.set_name("Kratiraj")
emp.set_salary(10500)
emp.display()


















































