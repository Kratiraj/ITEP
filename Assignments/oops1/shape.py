"""
16. Write a Java program to create a class called 
"Shape" with abstract methods for calculating area and perimeter, 
and subclasses for "Rectangle", "Circle", and "Triangle"."""

from math import pi
class shape:

       
    def Rectangle(self,l,b):
        self.__area=l*b
        self.__perimeter=2*(l+b)
        print(f"Area of Rectangle: {self.__area}")
        print(f"Perimeter of Rectangle :{self.__perimeter}")

    def Circle(self,r):
        self.__CircleArea=pi*r*r
        self.__circumference=2*pi*r
        print(f"Area of Circle:{self.__CircleArea}")
        print(f"Circumference of Circle:{self.__circumference}")

    def Triangle(self,b,h):
        self.__TriArea=(b*h)/2
        print(f"Area of Triangle:{self.__TriArea}")

s1=shape()
s1.Triangle(12,4)
s1.Circle(7)
s1.Rectangle(6,4)
    
        