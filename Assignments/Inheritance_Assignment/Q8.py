# 8. Online Food Delivery
# Parent:
# FoodItem
# Derived:
# Pizza
# Burger
# Sandwich
# Calculate total bill.

from abc import ABC,abstractmethod

class FoodItem(ABC):
    @abstractmethod
    def total_bill(self):
        pass

class Pizza(FoodItem):
    def total_bill(self,bill):
        discount_bill = bill - (bill*25/100)
        after_gst = discount_bill + (discount_bill*18/100)
        print(f"Total Bill Without Discount : {bill}")
        print(f"After Discount : {discount_bill}")
        print(f"Final Bill : {after_gst}")

class Burger(FoodItem):
    def total_bill(self,bill):
            discount_bill = bill - (bill*25/100)
            after_gst = discount_bill + (discount_bill*18/100)
            print(f"Total Bill Without Discount : {bill}")
            print(f"After Discount : {discount_bill}")
            print(f"Final Bill : {after_gst}")


class Sandwich(FoodItem):
     def total_bill(self,bill):
             discount_bill = bill - (bill*25/100)
             after_gst = discount_bill + (discount_bill*18/100)
             print(f"Total Bill Without Discount : {bill}")
             print(f"After Discount : {discount_bill}")
             print(f"Final Bill : {after_gst}")
print("--"*50)
pizza=Pizza()
pizza.total_bill(1000)
print("--"*50)
burger = Burger()
burger.total_bill(700)
print("--"*50)
sandwich=Sandwich()
sandwich.total_bill(500)
print("--"*50)