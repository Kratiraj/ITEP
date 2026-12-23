# 6. Write a Java program to create a class called "Employee" with a name, job title, and salary attributes, and methods to calculate and update salary.

class Employee:

    def __init(self,name,title,salary,presentDay,totalday):
        self.__name = name
        self.__title = title
        self.__salary = salary
        self.__presentDay = presentDay
        self.__totalday = totalday


     
    def increment_decrement(self):
        if self.__presentDay==300:
            return self.__salary + 15000
        elif self.__presentDay<300:
            day_salary = self.__salary / self.__totalday
            final_salary = self.__presentDay  * day_salary
            return final_salary

        else:
            return None



    def calculate(self):
        day_salary = self.__salary / self.__totalday
        final_salary = self.__presentDay  * day_salary
        return final_salary


    def display():
                print(self.__name,self.__title,self.__salary,self.__presentDay,self.__totalday)  


cal = Employee("krati","engineer",2000,300,365)
cal.calculate()
cal.increment_decrement()
cal.display()   