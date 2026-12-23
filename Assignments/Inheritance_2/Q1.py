# 1. Employee Bonus Calculator
# Problem Statement

# A company gives bonuses differently based on employee type.

# Create:

# abstract class Employee
# child classes:
# Developer
# Manager
# Intern

# Rules:

# Developer → 20% bonus
# Manager → 35% bonus
# Intern → fixed ₹5000 bonus
# Requirements

# Methods:

# calculate_bonus()
# display_details()
# Concepts
# Abstract class
# Method overriding
# Business logic


from abc import ABC,abstractmethod 

class Employee(ABC):



    @abstractmethod
    def calculate_bonus():
        pass


    def display_details():
        pass

class Developer(Employee):
    def __init__(self,name,salary):
            self.name = name
            self.salary = salary

    def calculate_bonus(self):
        bonus = self.salary*20/100
        total_salary = self.salary + bonus
        return bonus,total_salary

    def display_details(self):
         bonus,total_salary = self.calculate_bonus()
         print(f"Name : {self.name}\nSalary : {self.salary}\nBonus : {bonus}\nTotal Salary : {total_salary}")
print("*"*50)
class Manager(Employee):
    def __init__(self,name,salary):
            self.name = name
            self.salary = salary

    def calculate_bonus(self):
        bonus = self.salary*35/100
        total_salary = self.salary + bonus
        return bonus,total_salary

    def display_details(self):
         bonus,total_salary = self.calculate_bonus()
         print(f"Name : {self.name}\nSalary : {self.salary}\nBonus : {bonus}\nTotal Salary : {total_salary}")
print("*"*50)
class Intern(Employee):
    def __init__(self,name,salary):
            self.name = name
            self.salary = salary

    def calculate_bonus(self):
        bonus = 5000
        total_salary = self.salary + bonus
        return bonus,total_salary

    def display_details(self):
         bonus,total_salary = self.calculate_bonus()
         print(f"Name : {self.name}\nSalary : {self.salary}\nBonus : {bonus}\nTotal Salary : {total_salary}")


print("-"*50)
d = Developer("Kratiraj",50000)
d.calculate_bonus()
d.display_details()
print("-"*50)
m = Manager("Vikas",80000)
m.calculate_bonus()
m.display_details()
print("-"*50)
i = Intern("Yash",25000)
i.calculate_bonus()
i.display_details()
print("-"*50)

