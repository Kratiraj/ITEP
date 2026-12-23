"""
Student Result Checker
Create a class Student with fields: name, mathMarks, scienceMarks.
Use setters to assign values. Add a method getAverage()."""

class ResultChecker:

    def set(self,name,mathMarks,scienceMarks):
         self.__name=name
         self.__mathMarks=mathMarks
         self.__scienceMarks=scienceMarks

    def get(self):
         print(self.__name,self.__mathMarks,self.__scienceMarks)

    def getAverage(self):
         return ((self.__mathMarks+self.__scienceMarks)/2)

obj=ResultChecker()
obj.set("Rohit",57,98)
obj.get()
print(obj.getAverage())


obj1=ResultChecker()
obj1.set("Mohit",89,88)
obj1.get()
print(obj1.getAverage())