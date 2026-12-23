# 27. Game Character Attack System
# Problem Statement

# Game characters attack differently.

# Create:

# abstract class Character

# Child:

# Archer
# Warrior
# Mage

from abc import ABC, abstractmethod

class Character(ABC):

    def __init__(self, name, health):
        self.__name = name
        self.__health = health

    def get_name(self):
        return self.__name

    def get_health(self):
        return self.__health

    @abstractmethod
    def attack(self):
        pass

    def display_details(self):
        print("Character Name:", self.__name)
        print("Health:", self.__health)


class Archer(Character):

    def attack(self):
        print("Archer attacks using Bow and Arrow")


class Warrior(Character):

    def attack(self):
        print("Warrior attacks using Sword")


class Mage(Character):

    def attack(self):
        print("Mage attacks using Magic Spell")


a = Archer("Robin", 100)
w = Warrior("Thor", 150)
m = Mage("Merlin", 80)

a.display_details()
a.attack()

w.display_details()
w.attack()

m.display_details()
m.attack()
