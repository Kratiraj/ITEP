"""17. Electricity Bill System
Problem

Generate electricity bill.

Requirements

Consumer should contain:

consumer id
units consumed
Functionalities
Calculate bill
Add surcharge using static method
Display bill summary"""

class Electricity:

    charge=10

    def __init__(self,id,consumed):
        self.__id=id
        self.__consumed=consumed
        self.__calculatebill=0

    def calculatebill(self):
      if self.__consumed>=250:
        self.__calculatebill=self.__consumed*5
      elif self.__consumed>100:
         self.__calculatebill=self.__consumed*4
      else:
         self.__calculatebill=self.__consumed*3
      print("Total bill : ",self.__calculatebill)
      return  self.__calculatebill

    @staticmethod
    def surcharge(price):
       final=(price*10)/100
       return final

    def display(self):
       print("_"*50)
       print("Customer id :",self.__id)
       print('Unit Consumed :',self.__consumed)
       print("Total bill :",self.__calculatebill)
       f1=Electricity.surcharge(self.__calculatebill)
       print("Surplus Charge:",f1)
       print("Final bill :",self.__calculatebill+f1)

c1=Electricity(123,150)
t1=c1.calculatebill()
#f1=Electricity.surcharge(t1)
c1.display()

        