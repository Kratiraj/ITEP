"""4. Write a Java program to create a class called "Circle" 
with a radius attribute. You can access and modify this attribute.
 Calculate the area and circumference of the circle.
"""

class Circle:

    def __init__(self,radius):
        self.__radius=radius

    def set(self,radius):
        self.__radius=radius

    def area(self):
        self.__area=3.14*self.__radius*self.__radius
        print(f'Area of Circle is:{self.__area}')

    def circumference(self):
        self.__circumference=2*3.14*self.__radius
        print(f"circumference of circle:{self.__circumference}")

obj=Circle(20)
obj.area()
obj.__init__(10)
obj.area()
obj.circumference()



