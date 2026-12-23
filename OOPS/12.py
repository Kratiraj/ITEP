# Write a Java program to create a class called "Dog" with a name and breed attribute. Create two instances of the "Dog" class, set their attributes using the constructor and modify the attributes using the setter methods and print the updated values

class Dog:
    def __init__(self,name,breed):
        self.__name = name
        self.__breed = breed

    def set_name(self , name):
        self.__name = name

    def set_breed(self , breed):
        self.__breed = breed


    def get_name(self):
        return self.__name

    def get_breed(self):
        return self.__breed


    def display(self):
        print(f"{self.__name}\n{self.__breed}")


animal = Dog("Tiger","Labra")
animal.display()

animal.set_name("Sheru")
animal.set_breed("German Shepherd")

animal.display()
