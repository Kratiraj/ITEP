# 2. Delivery Charge Calculator
# Problem Statement

# A delivery company calculates delivery charges differently.

# Create:

# abstract class Delivery

# Child classes:

# BikeDelivery
# TruckDelivery
# DroneDelivery

# Rules:

# Bike → ₹5/km
# Truck → ₹15/km
# Drone → ₹20/km
# Input Example

# Distance = 10 km

# Expected Output
# Bike Delivery Charge = 50
# Truck Delivery Charge = 150

from abc import ABC,abstractmethod

class Delivery(ABC):

    @abstractmethod
    def charge(self):
        pass

class BikeDelivery(Delivery):
    def charge(self,cost):
        self.cost = cost
        distance  = int(input("Enetr the Distance : "))
        print(f"Bike Delivery Charge : {distance*cost}")

class TruckDelivery(Delivery):
    def charge(self,cost):
        self.cost = cost
        distance  = int(input("Enetr the Distance : "))
        print(f"Truck Delivery Charge : {distance*cost}")

class DroneDelivery(Delivery):
    def charge(self,cost):
        self.cost = cost
        distance  = int(input("Enetr the Distance : "))
        print(f"Drone Delivery Charge : {distance*cost}")

print("1.Bike Delivery")
print("2.Truck Delivery")
print("3.Drone Delivery")

choice = int(input("Choice : "))
# obj = None
if choice==1:
    b=BikeDelivery()
    b.charge(5)
elif choice==2:
    t=TruckDelivery()
    t.charge(15)
elif choice==3:
    d=DroneDelivery()
    d.charge(20)
else:
    print("Invalid INput....")
