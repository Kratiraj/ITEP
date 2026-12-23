# 17. Smart Appliance Controller
# Problem Statement

# Different appliances behave differently.

# Create:

# abstract class Appliance

# Child:

# Fan
# AC
# WashingMachine

from abc import ABC, abstractmethod


class Appliance(ABC):

    @abstractmethod
    def operate(self):
        pass



class Fan(Appliance):

    def operate(self):
        choice = input("Turn Fan ON/OFF: ").lower()

        if choice == "on":
            speed = int(input("Enter Fan Speed (1-5): "))

            if 1 <= speed <= 5:
                print("Fan is ON at speed", speed)
            else:
                print("Invalid Speed!")

        elif choice == "off":
            print("Fan is OFF")

        else:
            print("Invalid Choice!")



class AC(Appliance):

    def operate(self):
        choice = input("Turn AC ON/OFF: ").lower()

        if choice == "on":
            temp = int(input("Enter Temperature: "))

            if 16 <= temp <= 30:
                print("AC is ON at", temp, "°C")
            else:
                print("Invalid Temperature!")

        elif choice == "off":
            print("AC is OFF")

        else:
            print("Invalid Choice!")



class WashingMachine(Appliance):

    def operate(self):
        choice = input("Start Washing Machine? (yes/no): ").lower()

        if choice == "yes":
            print("Washing Machine Started!")
            print("Washing Clothes...")

        elif choice == "no":
            print("Washing Machine is OFF")

        else:
            print("Invalid Choice!")



print("1. Fan")
print("2. AC")
print("3. Washing Machine")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    obj = Fan()

elif choice == 2:
    obj = AC()

elif choice == 3:
    obj = WashingMachine()

else:
    print("Invalid Choice!")
    exit()

obj.operate()
