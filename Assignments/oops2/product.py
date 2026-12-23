"""8. Inventory Management System
Problem

Create product inventory software.

Requirements

Each product should contain:

product id
product name
quantity
price
Functionalities
Add stock
Reduce stock after purchase
Prevent negative stock
Calculate inventory value
Concepts Practiced
arithmetic inside classes
validations
inventory logic"""

class IMS:

    def __init__(self,productId,name,quantity,price):
        self.__id=productId
        self.__name=name
        self.__quantity=quantity
        self.__price=price
        self.__stock=0

    def addstock(self,qty):
        if qty>0:
         self.__quantity+=qty
         print("Stock is Added Succesfully...")
        else:
           print(f"{qty} : Added Stock Quantity is Invalid....")

    def purchaseStock(self,qty):
       if qty>0 and self.__quantity-qty>=0:
          self.__quantity-=qty
          print("Purchase Successfully...")
       else:
          print(f"{qty} : Purchase Not been done...")

    def calculate(self):
       sum=self.__quantity*self.__price
       print(f"Price of Whole Inventory : {sum}")

    def display(self):
       print("_"*50)
       print(f"Product Id : {self.__id}")
       print(f"Product name : {self.__name}")
       print(f"Quantity of product : {self.__quantity}")
       print(f"Price of Product : {self.__price}")
       print("_"*50)

i1=IMS(101,"pen",100,5)
i1.display()
i1.addstock(-20)
i1.display()
i1.calculate()
i1.purchaseStock(178)
i1.display()