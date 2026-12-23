"""16. Train Reservation System
Problem

Design ticket reservation system.

Requirements

Train should contain:

train number
total seats
booked seats
Functionalities
Reserve seat
Cancel seat
Display available seats"""

class Train:

    def __init__(self,number,seat):
        self.__number=number
        self.__totalseat=seat
        self.__book=0

    def Reserveseat(self,book):
        if book>0 and self.__totalseat-book>=0:
            self.__totalseat-=book
            self.__book+=book
            print(f"{book} : Ticket Booked...")
        else:
            print("Ticket Not Booked.....")

    def cancelseat(self,ticket):
        if self.__book>=ticket:
            self.__book-=ticket
            self.__totalseat+=ticket
            print(f"{ticket} : Ticket Cancel Successfully...")

        else:
            print(f"Ticket is not Cancelled....")

    def display(self):
        print("Available Ticket : ",self.__totalseat)
        print(f"Book Ticket : {self.__book}")

t1=Train("T1234",100)
t1.Reserveseat(12)
t1.cancelseat(4)
t1.display()

        