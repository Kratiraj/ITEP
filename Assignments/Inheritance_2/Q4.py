# 4. Vehicle Parking Fee System
# Problem Statement

# Parking fees vary by vehicle type.

# Create:

# abstract class Vehicle

# Child classes:

# Bike
# Car
# Bus

# Rules:

# Bike → ₹10/hour
# Car → ₹30/hour
# Bus → ₹50/hour
from abc import ABC,abstractmethod
class Vehicle(ABC):
    def price(self):
        pass


class Bike(Vehicle):
    def price(self):
        hour = float(input("Hour : "))
        print(f"Bike Parking per Hour : {hour*10}")

class Car(Vehicle):
    def price(self):
        hour = float(input("Hour : "))
        print(f"Car Parking per Hour : {hour*30}")

class Bus(Vehicle):
    def price(self):
        hour = float(input("Hour : "))
        print(f"Bus Parking per Hour : {hour*50}")


print("1.Bike Parking ")
print("2.Car Parking ")
print("3.Bus Parking ")

obj = None
choice = int(input("Choice : "))

if choice==1:
    obj = Bike()
elif choice==2:
    obj=Car()
elif choice==3:
    obj=Bus()

else:
    print("Inavalid Inpuut...")

obj.price()
