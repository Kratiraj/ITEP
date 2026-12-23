"""6. Movie Ticket Booking System
Problem

Create a movie booking system.

Requirements

Each movie should have:

movie name
total seats
available seats
_________________
Functionalities
Book tickets
Cancel tickets
Prevent overbooking
Display seat availability

______________________
Concepts Practiced
state updates
validations
object behavior"""


class MBS:
    total_seat=100

    def __init__(self,name):
        self.__moviename=name
        self.__availability=MBS.total_seat
        self.__book=0

    def bookTicket(self,t):

        if self.__availability-t>= 0 and t>0:
            self.__availability-=t
            self.__book+=t
            print(f"{t} : Ticket Book Successfully...")
        else:
            print("Seat is not available...")

    def cancelTicket(self,t):
       if t>0 and self.__book>=t:
        self.__availability+=t
        self.__book-=t
        print(f"{t} : Ticket Cancel Successfully...")
       else:
           print("Ticket are not Cancelled...")


    def availability(self):
        print("_"*50)
        print(f"Movie name : {self.__moviename}")
        print(f"Seat Availability :{self.__availability}")
        print(f"Self Book ticket : {self.__book}")

m1=MBS("Border")
m1.bookTicket(6)
m1.availability()
m1.cancelTicket(4)
m1.availability()

m2=MBS("Avenger")
m2.bookTicket(4)
m2.availability()