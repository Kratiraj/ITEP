"""19. Flight Reservation System
Problem

Create airline reservation software.

Requirements

Flight should contain:

flight number
total seats
booked seats
Functionalities
Book ticket
Cancel ticket
Prevent overbooking"""

class Flight:

    def __init__(self,number,seat):
        self.__number=number
        self.__seat=seat
        self.__book=0

    def bookticket(self,tkt):
        if tkt>0 and self.__seat-tkt>=0:
            print(tkt," : Ticket booked.... ")
            self.__seat-=tkt
            self.__book=tkt
        else:
            print("Ticket not booked....")

    def Cancelticket(self,tkt):
        if self.__book>=tkt:
            self.__book-=tkt
            self.__seat+=tkt
            print("Booked Ticket Cancelled....")
        else:
            print("Ticket Not Cancelled....")

    def display(self):
        print("_"*50)
        print("Flight Number:",self.__number)
        print("Total book seat:",self.__book)
        print("Total Seat Remains:",self.__seat)


f1=Flight("F12",100)
f1.bookticket(100)
f1.display()

f2=Flight("F11",120)
f2.bookticket(43)
f2.display()
        