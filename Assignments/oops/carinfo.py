"""Car Info Manager
Create a class Car with fields: brand, model, and year.
Use setters to assign values. Create a method to print full car info."""

class car:

    def __init__(self,brand="",model="",year=0):
        self.__brand=brand
        self.__model=model
        self.__year=year

    def set(self,brand,model,year):
        self.__brand=brand
        self.__model=model
        self.__year=year

    def display(self):
        print(self.__brand,self.__model,self.__year)

obj=car()
obj.set("ferrari","f12",2024)
obj.display()









"""print(type(car))     # <class 'type'>
print(type(type))    # <class 'type'>
print(type(obj))  # <class 'type'>"""
"""
print(isinstance(type, type))  # True
print(type(type) is type)      # True
print(id(type))
print(id(type(type)))"""

