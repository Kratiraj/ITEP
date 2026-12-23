"""
13. Write a Java program to create a class called "Inventory" 
with a collection of products and methods to add and remove products, and to check for low inventory."""


class Inventory:

    def __init__(self):
        self.__product=[]

    def add(self,product):
        self.__product.append(product)
        print(f"{product} Add Succesfully ....")

    def remove(self,product):
        if product in self.__product:
          self.__product.remove(product)
          print(f"{product} removed successfully...")
        else:
            print("Product is not list...")

    def get(self):
        print(self.__product)


i1=Inventory()
i1.add("Biscuit")
i1.add("wheat")
i1.add("Flour")
i1.add("Rice")
i1.add("Flour")
i1.get()
i1.remove("Flour")
i1.get()



