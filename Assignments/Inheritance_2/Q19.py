# 19. Courier Service Pricing
# Problem Statement

# Pricing depends on package type.

# Create:

# abstract class Courier

# Child:

# NormalCourier
# ExpressCourier
# SameDayCourier


from abc import ABC, abstractmethod


class Courier(ABC):

    @abstractmethod
    def calculate_price(self):
        pass

class NormalCourier(Courier):

    def calculate_price(self):
        weight = float(input("Enter Package Weight (kg): "))
        price = weight * 50

        print("Normal Courier Price: Rs.", price)



class ExpressCourier(Courier):

    def calculate_price(self):
        weight = float(input("Enter Package Weight (kg): "))
        price = weight * 100

        print("Express Courier Price: Rs.", price)



class SameDayCourier(Courier):

    def calculate_price(self):
        weight = float(input("Enter Package Weight (kg): "))
        price = weight * 150

        print("Same Day Courier Price: Rs.", price)


print("1. Normal Courier")
print("2. Express Courier")
print("3. Same Day Courier")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    obj = NormalCourier()

elif choice == 2:
    obj = ExpressCourier()

elif choice == 3:
    obj = SameDayCourier()

else:
    print("Invalid Choice!")
    exit()

obj.calculate_price()
