'''Product Inventory
Create a class Product with fields: productId, name, quantity, price.
Use setters to assign values. Add a method to calculate total value (quantity * price).'''

class productInventory:

    def __init__(self,id=0,name="",qty=0,price=0):
        self.__productId=id
        self.__name=name 
        self.__quantity=qty
        self.__price=price 

    def set(self,id):
        self.__id=id

    def set2(self,name):
        self.__name=name

    def set3(self,qty):
        self.__quantity=qty

    def set4(self,price):
        self.__price=price

    def calculate(self):
        cal=self.__quantity*self.__price
        return cal

obj=productInventory()
obj.set(101)
obj.set2("gourav")
obj.set3(45)
obj.set4(100)
t=obj.calculate()
print(t)


        