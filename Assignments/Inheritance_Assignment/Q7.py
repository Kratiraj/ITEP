# 7. Shopping Cart System

# Base:

# Product

# Derived:

# Electronics
# Grocery
# Clothing

# Apply discounts.
from abc import ABC,abstractmethod
class product(ABC):
    @abstractmethod
    def discount(self):
        pass

class Electronics(product):
    def discount(self,price):
        print(f"Total bill : {price}")
        print(f"Discount On Electronic items : {price*30/100}")
    

class Grocery(product):
    def discount(self,price):
        print(f"Total bill : {price}")
        print(f"Discount On Grocery Items : {price*20/100}")
    

class Clothes(product):
    def discount(self,price):
        print(f"Total bill : {price}")
        print(f"Discoun On Clothes : {price*10/100}")
    

print("--"*50)
ele = Electronics()
ele.discount(15000)
print("--"*50)
gro = Grocery()
gro.discount(6000)
print("--"*50)
cloth = Clothes()
cloth.discount(10000)
print("--"*50)

