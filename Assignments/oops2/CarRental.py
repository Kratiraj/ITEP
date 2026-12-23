"""12. Car Rental System
Problem

Create a car rental platform.

Requirements

Each car:

car number
model
rental price per day
availability
Functionalities
Rent car
Return car
Calculate rent amount
Prevent renting unavailable cars"""

class car:

    def __init__(self,number,model,rent):
        self.__number=number
        self.__model=model
        self.__rent=rent
        self.__available=True

    def rentcar(self):
        if self.__available==True:
            self.__available=False
            print("Car Rented...")    
        else:
            print("Car not Rented...")    
    def returncar(self):
        if self.__available==False:
            print("Car Returned...")
            self.__available=True
        else:
            print("Car is not Returned")

    def calculaterent(self,t):
        rent=self.__rent*t
        print(f"Total Rent : {rent}")

    def display(self):
        print(f"Car Name :{self.__number}")
        print(f"Model :{self.__model}")
        print(f"Rent :{self.__rent}")
        print(f"Status :{self.__available}")


c1=car("benz","b12",50000,)
c1.calculaterent(5)

print("_"*50)
c2=car("mercedes","m12",70000)
c1.rentcar()
c1.display()
c1.returncar()
c1.calculaterent(7)