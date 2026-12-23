"""14. Restaurant Billing System
Problem

Create restaurant order system.

Requirements

Each order:

table number
ordered items
prices
_____________-
Functionalities
Add items
Remove items
Calculate total bill
_____________________________
Add service tax using static method"""


class Restaurant:
   st=9
   def __init__(self,tablenumber):

        self.__tablenumber=tablenumber
        self.__orderitem=[]
        self.__price=[]

   def add(self,itemname,price):

       self.__orderitem.append(itemname)
       self.__price.append(price)
       print("Element add Successfully...")

   def remove(self,itemname):

       for i in range(len(self.__orderitem)):
           if itemname == self.__orderitem[i]:
               self.__orderitem.remove(itemname)
               self.__price.remove(self.__price[i])
               print("Element found...")
               break
       else:
           print("Element not found...")

   def calculatebill(self):
       self.__total=0
       for i in self.__price:
           self.__total+=i
       return self.__total

   def display(self):
       print("_"*50)
       print(f"TableNumber:{self.__tablenumber}")
       print(f"Order Item : {self.__orderitem}")
       print(f"price : {self.__price}")
       print(f"Total bill : {self.calculatebill()}")
   @staticmethod
   def servicetax(price):
       price=price+((price*Restaurant.st)/100)
       print(f"Price after Adding tax ... \nPrice is :{price}")

r1=Restaurant(10)
r1.add("Dal Makhani",500)
r1.add("Rice",1100)
r1.add("Pizza",1000)
r1.display()
r1.remove("Rice")
r1.display()
Restaurant.servicetax(r1.calculatebill())

print("_"*50)


           
               
       

      