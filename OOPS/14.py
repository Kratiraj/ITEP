# 4. Write a Java program to create a class called "Circle" with a radius attribute. You can access and modify this attribute. Calculate the area and circumference of the circle.

class Cicle:
    def __init__(self,radius):
        self.__radius = radius

    def set_radius(self,radius):
        self.__radius = radius

    def area(self):
        area = (3.14 * (self.__radius**2))
        return area

    def circumference(self):
        circumference = (2*3.14*self.__radius)
        return circumference

    def display(self):
        print(f"Area of circle = {self.area()}\nCircumference of area = {self.circumference()}")


cal = Cicle(20)
cal.display()
cal.set_radius(30)
cal.display()