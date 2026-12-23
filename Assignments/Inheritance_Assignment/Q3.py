# 3. Employee Management

# Base class Employee.

# Derived:

# Developer
# Tester
# HR

# Calculate salaries differently.

from abc import ABC , abstractmethod

class employee:
    @abstractmethod
    def salary(self):
        pass

class Developer(employee):
    def salary(self,monthly_salary):
        # monthly_salary = int(input("Enter developer salary = "))
        bonus = monthly_salary*30/100
        print(f"Developer Salary is {monthly_salary+bonus}")

class Tester(employee):
    def salary(self):
        monthly_salary = int(input("Enter tester Salary = "))
        print(f"Tester Salary is {12*monthly_salary}")

class HR(employee):
    def salary(self):
        monthly_salary = int(input("Enter hr Salary = "))
        print(f"HR Salary is {12*monthly_salary}")


developer=Developer()
developer.salary(85000)
print("-"*50)

tester = Tester()
tester.salary()
print("-"*50)

hr = HR()
hr.salary()
