"""Mobile Phone Store
Create a class Mobile with fields: brand, model, price.
Use setters to set values. Create a method to check if phone is affordable (price < 20000).

"""

class Mobile:

    def set(self,brand,model,price):
        self.__brand=brand
        self.__model=model
        self.__price=price

    def get(self):
        print(self.__brand,self.__model,self.__price)
    def affordable(self):
        if self.__price<20000:
            print(f"{self.__brand} is Affordable")
        else:
            print(f"{self.__brand} is not Affordable")


obj=Mobile()
obj.set("Redmi","note12",19000)
obj.affordable()

obj1=Mobile()
obj1.set("Google","g5",20000)
obj1.affordable()