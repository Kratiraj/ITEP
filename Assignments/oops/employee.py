#Employee Record System
#Create a class Employee with private fields: id, name, and salary.
#Use setter methods to assign values. Add a method to display employee details.

class employee:

    def __init__(self,id=0,name="",salary=0):
        self.__id=id
        self.__name=name
        self.__salary=salary

    #def set(self,id,name,salary):
       # self.__id=id
       # self.__name=name
       # self.__salary=salary


    def set(self,id):
            self.__id=id
    def set1(self ,name):
            self.__name=name
    def set2(self,salary):
            self.__salary=salary
    def get(self):
        print(f"id:{self.__id},name:{self.__name},salary:{self.__salary}")


obj=employee()
obj.set(101)
obj.set1("kratiraj")
obj.set2(25000)
obj.get()

obj1=employee()
obj1.set1("rohit")
obj1.get()

