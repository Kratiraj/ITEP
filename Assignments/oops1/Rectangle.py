"""
3. Write a Java program to create a class called "Rectangle" with 
width and height attributes.
 Calculate the area and perimeter of the rectangle."""

class Rectangle:
    heigth=None
    width=None
    def __init__(self,heigth,width):
        self.__heigth=heigth
        self.__width=width

    def area(self):
        self.__area=self.__heigth*self.__width
        print("Area of Rectangle:",self.__area)

    def perimeter(self):
        self.__perimeter=2*(self.__heigth+self.__width)
        print("Perimeter of rectangle:",self.__perimeter)

    def display(self):
        print(f"Height of Rectangle:{self.__heigth}\nwidth of Rectangle:{self.__width}")

obj=Rectangle(23,45)
obj.area()
obj.perimeter()
obj.display()
print()
obj1=Rectangle(30,40)
obj1.display()
obj1.area()
obj1.perimeter()
        