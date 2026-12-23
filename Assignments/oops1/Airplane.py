"""2. Write a Java program to create a class called "Airplane" with a 
flight number, destination, and departure time attributes, and methods to check flight status and delay."""

from datetime import datetime 

class Airplane:

    def __init__(self,number,destination,departtime,sch):

        self.__flightNumber=number
        self.__destination=destination
        self.__departureTime=datetime.strptime(departtime,"%H:%M").time()
        self.__status=sch

    def checkStatus(self):
        time = datetime.strptime(datetime.now().strftime("%H:%M"), "%H:%M").time()

        if self.__status.lower()=="cancelled":
             print(f"{self.__flightNumber} is {self.__status}")
        elif time<self.__departureTime:
            print(f"{self.__flightNumber} scheduled at {self.__departureTime} ")
        elif time>=self.__departureTime:
            print(f"{self.__flightNumber} is Departed")

    def delayed(self,time):
        time=datetime.strptime(time,"%H:%M").time()
        old = datetime.combine(datetime.today(), self.__departureTime)
        new = datetime.combine(datetime.today(), time)
        h = new - old
        print(h)
        self.__status="Delayed"
        self.__departureTime=time

    def get(self):
        print("*"*50)
        print(f"flight number : {self.__flightNumber}\nDestination : {self.__destination}\nDeparture time:{self.__departureTime}\nStatus : {self.__status}")
        


a1=Airplane("A123","Indore","10:30","Scheduled")
a1.checkStatus()
a1.delayed("12:15")

a2=Airplane("A213","delhi","12:00","Delayed")
a2.checkStatus()
a2.delayed("23:10")

a3=Airplane("A134","mumbai","1:00","Scheduled")
a3.checkStatus()


a1.get()
a2.get()
a3.get()
        