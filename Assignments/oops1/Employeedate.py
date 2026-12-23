"""
9. Write a Java program to create a class called "Employee" with a name, salary, and 
hire date attributes, and a method to calculate years of service."""

from datetime import datetime

class Employee:

    def __init__(self,name,salary,date):
        self.__name=name
        self.__salary=salary
        self.__date=datetime.strptime(date,"%d-%m-%Y")

    def yearOfService(self):
        today=datetime.today()
        self.__yos=today-self.__date

        t=int(self.__yos.days)
        y=t//365
        t=t%365
        
        
        print(f"year of Service: {y} year and {t} day")
        #print(f"in days:{self.__yos}")

    def get(self):
        print(f"name:{self.__name}")
        print(f"Salary:{self.__salary}")
        print(self.__date.strftime("%d-%m-%Y"),)

obj=Employee("gourav",14000,"5-11-2024")
obj.yearOfService()
obj.get()
    
