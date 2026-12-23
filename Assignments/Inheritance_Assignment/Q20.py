# 20. Gaming Characters
# Character
# Warrior
# SuperWarrior

# Add special powers.

class character:
    def __init__(self,name):
        self.name = name


    def dispaly(self):
        print(f"Name : {self.name}")


class Warrior(character):
    def __init__(self,name,health,fighter):
        super().__init__(name)
        self.health = health
        self.fighter = fighter

    def warrior_dispaly(self):
        self.dispaly()
        print(f"Health : {self.health}\nFighter : {self.fighter}")


class SuperWarrior(Warrior):
    def __init__(self, name, health, fighter):
        super().__init__(name, health, fighter)

    def special_powers(self):
        self.warrior_dispaly()
        print("Special Powers:")
        print("1. Fire Attack")
        print("2. Super Strength")
        print("3. Flying Ability")
        print("4. Healing Power")

obj = SuperWarrior("Samurai",100,"Sword_Fighter")
obj.special_powers()

        