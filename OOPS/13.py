# Write a Java program to create a class called "Rectangle" with width and height attributes. Calculate the area and perimeter of the rectangle.

class Rectangle:
    def __init__(self , width , height):
        self.__width = width
        self.__height = height

    def area(self):
        area = self.__height * self.__width
        return area
    def perimeter(self):
        perimeter = 2 * (self.__width + self.__height)
        return perimeter

    def display(self):
        print(f"Area of rectangle = {self.area()}\nPerimeter of rectangle = {self.perimeter()}")


cal = Rectangle(45,56)

cal.display()