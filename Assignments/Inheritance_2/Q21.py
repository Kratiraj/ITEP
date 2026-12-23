# 21. Online Subscription Plans
# Problem Statement

# Streaming app has multiple subscription plans.

# Create:

# abstract class Subscription

# Child:

# BasicPlan
# StandardPlan
# PremiumPlan

# Each has different:

# price
# screen limits

from abc import ABC , abstractmethod
class Subscription(ABC):
    def __init__(self , price,screen):
        self.__price = price
        self.__screen = screen

    
    @abstractmethod
    def plan(self):
        pass

    def get_price(self):
        return self.__price

    def get_screen(self):
        return self.__screen


    

class BasicPlan(Subscription):
    def plan(self):
        print(f"Price : {self.get_price()}\nScreen : {self.get_screen()}")

class StandardPlan(Subscription):
    def plan(self):
        print(f"Price : {self.get_price()}\nScreen : {self.get_screen()}")
        
class PremiumPlan(Subscription):
    def plan(self):
        print(f"Price : {self.get_price()}\nScreen : {self.get_screen()}")

obj = None


print("1.Basic Plan")
print("2.Standard Plan")
print("3.Premium Plan")

choice = int(input("Choice : "))
price = int(input("Price : "))
screen = int(input("Screen : "))

if choice == 1:
    obj = BasicPlan(price,screen)
elif choice==2:
    obj = StandardPlan(price,screen)
elif choice==3:
    obj = PremiumPlan(price,screen)
else:
    print("Invalid Input.....")

obj.plan()