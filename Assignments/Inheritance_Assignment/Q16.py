# 16. E-commerce User Roles
# User
# Seller(User)
# PremiumSeller(Seller)

# Add premium benefits.

class User():
    def __init__(self,name,email,user_id):
        self.__name = name
        self.__email = email
        self.__user_id = user_id

    def display_user(self):
        print(f"Name:{self.__name}\nEmail : {self.__email}\nUser_ID : {self.__user_id}")

class Seller(User):
    def __init__(self,name,email,user_id,product,quantity):
        super().__init__(name,email,user_id)
        self.__product = product
        self.__quantity = quantity

    def display_seller(self):
        self.display_user()
        print(f"Product : {self.__product}\nQuantity : {self.__quantity}")


class PremiumSeller(Seller):
    def __init__(self,name,email,user_id,product,quantity,discount,price):
        super().__init__(name,email,user_id,product,quantity)
        self.__discount=discount
        self.__price = price

    def display_premium(self):
        self.display_seller()
        print(f"Discount : {self.__price + (self.__price*self.__discount)}")


obj = PremiumSeller("Kratiraj", "abc@gmail", 101, 5 , 10 , 20 , 500)
obj.display_premium()
