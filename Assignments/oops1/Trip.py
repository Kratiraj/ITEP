# 19. Write a Java program to create a class with methods to search for flights
#  and hotels, and to book and cancel reservations.


class Trip:

    hotels=["Taj Hotel","Radisson","Marriot","Sayaji","Greeland"]
    flight=["Indore to Delhi","Indore to Banglore","Delhi to Mumbai","Mumbai to goa"]

    def __init__(self):
       self.__bookflight=[]
       self.__bookHotel=[]

    def searchFlight(self,r):
        if r in Trip.flight:
            print("_"*50)
            print(f"{r} : flight Is available")
            print("To book press : y")
            s=input("For book Press : ")
           
            if s=="y":
               self.bookflight(r)

        else:
            print(f"{r} is not available")

    def searchHotel(self,r):
        if r in Trip.hotels:
         print("_"*50)
         print(f"{r} : Is available")
         print("To book press : y")
         s=input("For book press : ")
         if s=='y':
            self.bookhotel(r)
        else:
         print(f"{r} is not available")

    def bookflight(self,fligth):
       if fligth in Trip.flight and fligth not in self.__bookflight :
          self.__bookflight.append(fligth)
          print(f"{fligth}: booking is succesful...")
       else:
          print(f"{fligth}: booking is not successful..")

    def bookhotel(self,hotel):
           print("_"*50)
           if hotel in Trip.hotels and hotel not in self.__bookHotel :
              self.__bookHotel.append(hotel)
              print(f"{hotel}: booking is succesful...")
           else:
              print(f"{hotel}: booking is not successful..")

    def cancelFlight(self,flight):
       print("_"*50)
       if flight in self.__bookflight:
          self.__bookflight.remove(flight)
          print(f"{flight} : Reseveration Cancel Successfully..")
       else:
          print(f"{flight} : There is no booking ..")

    def cancelHotel(self,str):
           print("_"*50)
           if str in self.__bookHotel:
              self.__bookHotel.remove(str)
              print(f"{str} : Reseveration Cancel Successfully..")
           else:
              print(f"{str} : There is no booking ..")

    
          


t1=Trip()
t1.searchFlight("Indore to Delhi")
t1.searchHotel("Radisson")
t1.cancelFlight("Indore to Delhi")
t1.cancelHotel("Taj Hotel")

    
       
          


