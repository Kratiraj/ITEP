# 25. Ride Booking App

# Abstract:

# Ride

# Derived:

# BikeRide
# CabRide
# AutoRide

# Calculate fare.

from abc import ABC , abstractmethod

class Ride(ABC):
    @abstractmethod
    def rider(self):
        pass



class BikeRide(Ride):

    def rider(self):
        Distace = int(input("Enter The Distance : "))
        price = int(input("Enter The Price : "))
        bill = Distace*price
        print("-"*50)
        print(f"Distance : {Distace}km\nPrice Per KM : {price}\nTotal Bill : {bill}")


class CarRide(Ride):

     def rider(self):
            Distace = int(input("Enter The Distance : "))
            price = int(input("Enter The Price : "))
            bill = Distace*price
            print("-"*50)
            print(f"Distance : {Distace}km\nPrice per KM : {price}\nTotal Bill : {bill}")


class AutoRide(Ride):
      def rider(self):
            Distace = int(input("Enter The Distance : "))
            price = int(input("Enter The Price : "))
            bill = Distace*price
            print("-"*50)
            print(f"Distance : {Distace}km\nPrice per KM : {price}\nTotal Bill : {bill}")


print("1.BikeRider")
print("2.CarRider")
print("3.AutoRider")

choice  = int(input("Enter the choice : "))

if choice == 1:
    obj = BikeRide()
    obj.rider()
elif choice ==2:
    obj = CarRide()
    obj.rider()
elif choice == 3:
    obj = AutoRide()
    obj.rider()
else:
     print("Invalid Choice : ")