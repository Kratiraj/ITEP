"""11. E-Commerce Product System
Problem

Create product system for online store.

Requirements

Each product should have:

product name
price
category
__________________
Functionalities
Apply GST using static method
Apply category discount
Display final price
__________________
Concepts Practiced
static methods
calculations
reusable logic"""

class product:
    
    def __init__(self,name,price,category):
        self.__prodname=name
        self.__price=price
        self.__category=category
        self.__final=0
        

    def price(self):
        print(self.__price)
        return self.__price
    
    
    @staticmethod
    def gst(pri):
        gst_amt=(pri*18)/100
        return gst_amt


    def categorydiscount(self):
        if self.__category=="Electronic":
            print("Discount is 5%...")
            return self.__price-((self.__price*5)/100)
           

        elif self.__category=="Grocery":
            print("Discount is 10%...")
            return self.__price-((self.__price*10)/100)
            

        else:
            print("Discount is 15%...")
            return self.__price-(self.__price*15)/100
            


   
    def displayfinalPrice(self):

        print(f"Product name : {self.__prodname}")
        print(f"Original Price : {self.__price}")
        t=self.categorydiscount()
        print(f"Product price : {t}")
        gst=product.gst(t)
        print(f"Gst : {gst}")
        self.__final=t+gst
        print(f"Final Price is : {self.__final}")
        




p1=product("flour",2000,"Grocery")
p2=product("Mobile",15000,"Electronic")
p3=product("Laptop",25000,"Electronic")



p1.displayfinalPrice()
print("_"*50)


p2.displayfinalPrice()

        
        
        