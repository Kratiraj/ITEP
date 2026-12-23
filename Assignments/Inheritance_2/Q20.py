# 20. Ticket Booking System
# Problem Statement

# Ticket prices differ by seat category.

# Create:

# abstract class Ticket

# Child:

# SilverTicket
# GoldTicket
# PlatinumTicket


from abc import ABC, abstractmethod


class Ticket(ABC):

    @abstractmethod
    def calculate_price(self):
        pass



class SilverTicket(Ticket):

    def calculate_price(self):
        quantity = int(input("Enter Number of Tickets: "))
        price = quantity * 100

        print("Silver Ticket Total Price: Rs.", price)


class GoldTicket(Ticket):

    def calculate_price(self):
        quantity = int(input("Enter Number of Tickets: "))
        price = quantity * 200

        print("Gold Ticket Total Price: Rs.", price)



class PlatinumTicket(Ticket):

    def calculate_price(self):
        quantity = int(input("Enter Number of Tickets: "))
        price = quantity * 300

        print("Platinum Ticket Total Price: Rs.", price)



print("1. Silver Ticket")
print("2. Gold Ticket")
print("3. Platinum Ticket")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    obj = SilverTicket()

elif choice == 2:
    obj = GoldTicket()

elif choice == 3:
    obj = PlatinumTicket()

else:
    print("Invalid Choice!")
    exit()

obj.calculate_price()
