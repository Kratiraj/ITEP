 # Write a Java program to create a class called "Employee" with a name, salary, and hire date attributes, and a method to calculate years of service.class Employee:
#     def __init__(self,name,salary,hire_date):
#         self.name = name
#         self.salary = salary
#         self.hire_date = hire_date
#     def calculate_years_of_service(self):
#         return (datetime.now() - self.hire_date).days / 365

import years

class Employee:
    def __init__(self,name,salary,hire_date,yrs_service):
        self.__name = name
        self.__salary  = salary
        self.__hire_date = hire_date
        self.__yrs_service = yrs_service


