"""6. Write a Java program to create a class called "Employee" with a name, job title, 
and salary attributes, and methods to calculate and update salary."""

class Employee:
    name=None
    job_title=None
    salary=None

    def __init__(self,name,title,salary):

        self.__name=name
        self.__title=title
        self.__salary=salary


    def updateSalary(self):
        self.__salary=self.__salary+((self.__salary*10)/100)

    def get(self):
        print(f"name :{self.__name}\nJob Title :{self.__title}\nsalary:{self.__salary}")

obj=Employee("gourav","IT",25000)
obj.get()
obj.updateSalary()
obj.get()


        