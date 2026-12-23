# 21. Shape Area Calculator
# Abstract class Shape.
# Derived:
# Circle
# Rectangle
# Triangle
# Implement area calculation.

from abc import ABC,abstractmethod
class Shape(ABC):
    

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    def area(self):
        radius=int(input("enter radius : "))
        print(f"area of circle : {3.14*radius*radius}")

class Rectangle(Shape):
    def __init__(self,length,breadth):
           self.length = length
           self.breadth = breadth

    def area(self):
        print(f"Area Of Rectangle : {self.length*self.breadth}")


class Triangle(Shape):
    def __init__(self,base ,height):
        self.base = base
        self.height = height

    def area(self):
        print(f"Area Of Trianhghle : {0.2*self.base*self.height}")


circle = Circle()
circle.area()
rectangle = Rectangle(10,20)
rectangle.area()
tri = Triangle(10,20)
rectangle.area()
