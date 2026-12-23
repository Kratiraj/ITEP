"""1. Write a Java program to create a class called "Person"
 with a name and age attribute. Create two instances of the "Person" class,
 set their attributes using the constructor, and print their name and age."""

class person:
    name=None
    age=None

    def __init__(self,name,age):

        self.__name=name
        self.__age=age

    def  show(self):
        print(f"name:{self.__name}")
        print(f"age:{self.__age}")
        print()

obj=person("gourav",25)
obj1=person("ramesh",34)
obj.show()
obj1.show()