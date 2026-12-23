# 1. Animal Sound System
# Create parent class Animal and child classes:
# Dog
# Cat
# Cow
# Override sound() method.


from abc import ABC , abstractmethod
class Animal:
    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks: Woof Woof!")

class Cat(Animal):

    def sound(self):
        print("Cat says: Meow Meow!")

class Cow(Animal):

    def sound(self):
        print("Cow says: Moo Moo!")

dog = Dog()
cat = Cat()
cow = Cow()

dog.sound()
cat.sound()
cow.sound()


