# 11. Shape Drawing Application
# Problem Statement

# A drawing app supports multiple shapes.

# Create abstract class Shape.

# Child:

# Circle
# Rectangle
# Triangle

# Each implements:

# draw()
# area()

from abc import ABC , abstractmethod


class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def draw(self):
        for i in range(6):
            for j in range(6):
                if i==0 or j==0 or j==5 or i==5:
                    print("*",end=" ")
                else:
                    print(" ",end=" ")
            print()
    def area(self):
        radius = int(input("Radius : "))
        area_circle = 3.14*radius*radius
        print(f"Area Of Circle :{area_circle}")

class Rectangle(Shape):
    def draw(self):
        for i in range(6):
            for j in range(8):
                if i==0 or i==5 or (j==0 ) or j==7 :
                    print("*",end=" ")
                else:
                    print(" ",end=" ")
            print()

    def area(self):
        len = int(input("Length : "))
        bre = int(input("Breadth : "))

        area_rectangle = len*bre
        print(f"Area Of Rectangle : {area_rectangle}")

class Square(Shape):
    def draw(self):
        for i in range(6):
            for j in range(6):
                if i==0 or j==0 or j==5 or i==5:
                    print("*",end=" ")
                else:
                    print(" ",end=" ")
            print()
    def area(self):
        Sides = int(input("Sides : "))
        area_square = 4*Sides
        print(f"Area Of square :{area_square}")

obj = Circle()
obj.draw()
print("-"*50)
obj.area()
print("-"*50)
r = Rectangle()
r.draw()
print("-"*50)
r.area()
print("-"*50)
s = Square()
s.draw()
s.area()


