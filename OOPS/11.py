#  Write a Java program to create a class called "Person" with a name and age attribute. Create two instances of the "Person" class, set their attributes using the constructor, and print their name and age.


class person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age


    def display(self):
        print(f"{self.__name}\n{self.__age}")


person1 = person("Kratiraj",24)
person1.display()

person2 = person("kp",23)
person2.display()

    