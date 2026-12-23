"""Circle Geometry
Create a class Circle with field radius.
Use a setter to assign radius. Add methods to compute area and circumference."""


class Circle:
    __radius=None

    def set(self,r):
        self.__radius=r

    def area(self):
        self.__ar=3.14*self.__radius*self.__radius

    def circumference(self):
        self.__circum=2*3.14*self.__radius

    def get(self):
        print( f"area is {self.__ar}\ncircumference is {self.__circum}")

obj=Circle()
obj.set(10)
obj.area()
obj.circumference()
obj.get()


        