"""Rectangle Area Calculator
Create a class Rectangle with fields: length, width.
Use setters to assign values. Add a method to calculate area."""

class Rectangle:
         length=None
         breadth=None

         def set(self,length,breadth):
                 self.__length=length
                 self.__breadth=breadth

         def get(self):
                 print(self.__length,self.__breadth)

         def CalculateArea(self):
                 self.__ar=self.__length*self.__breadth
                 print(f"Area of Rectangle :{self.__ar}")

obj=Rectangle()
obj.set(40,50)
obj.get()
obj.CalculateArea()

rt=Rectangle()
rt.set(50,60)
rt.get()
rt.CalculateArea()
print(rt.length)