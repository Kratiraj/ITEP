"""3. Online Shopping Cart
Problem
Create a shopping cart system.

Requirements

A cart should:

store customer name
maintain list of products
maintain total bill
----------
Functionalities
Add product
Remove product
Calculate final amount
Apply discount using static method
Track total carts created

--------------------
Concepts Practiced
list inside object
object interaction
static method
class variable"""

class OnlineShopping:
    
   
    discount=10
    ct=0
    def __init__(self,name):
        self.__customername=name
        self.__Product=[]
        self.__totalbill=0
        OnlineShopping.ct+=1

    def addproduct(self,t):
        self.__totalbill+=t[1]
        self.__Product.append(t)

    def removeProduct(self,t):

        for i in self.__Product:
            if t in i[0]:
                self.__totalbill-=i[1]
                self.__Product.remove(i)
                print("Product remove successfully...")
                break
        else:
            print("Product is not found....")

    def get(self):
        return self.__totalbill
    
    @staticmethod
    def Calculatefinal(t):
        t-=(t*10)/100
        print(f"Final Bill is : {t}")

    def TrackCart(self):
        print(f"No of Cart is : {OnlineShopping.ct}")

    def display(self):
        print("_"*50)
        print(f"name : {self.__customername}")
        print(f"Product list : {self.__Product}")
        print(f"total bill : {self.__totalbill}")


n1=OnlineShopping("gourav")
n1.addproduct(["laptop",40000])
n1.addproduct(["mobile",10000])
n1.removeProduct("laptop")
OnlineShopping.Calculatefinal(n1.get())
n1.display()

n2=OnlineShopping("Rohit")
n2.addproduct(["watch",45000])
n2.addproduct(["BAt",5000])
n2.TrackCart()
n2.display()
OnlineShopping.Calculatefinal(n2.get())

