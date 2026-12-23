# 26. Water Bill Calculator
# Problem Statement

# Water charges vary by usage type.

# Create:

# Residential
# Commercial
# Agricultural


from abc import ABC, abstractmethod

class WaterBill(ABC):

    def __init__(self, customer_name, units):
        self.__customer_name = customer_name
        self.__units = units

    def get_name(self):
        return self.__customer_name

    def get_units(self):
        return self.__units

    @abstractmethod
    def calculate_bill(self):
        pass

    def display_details(self):
        print("Customer Name:", self.__customer_name)
        print("Water Units:", self.__units)


class Residential(WaterBill):

    def calculate_bill(self):
        bill = self.get_units() * 5
        print("Residential Water Bill:", bill)


class Commercial(WaterBill):

    def calculate_bill(self):
        bill = self.get_units() * 10
        print("Commercial Water Bill:", bill)


class Agricultural(WaterBill):

    def calculate_bill(self):
        bill = self.get_units() * 2
        print("Agricultural Water Bill:", bill)


r = Residential("Rahul", 100)
c = Commercial("Amit", 100)
a = Agricultural("Raj", 100)

r.display_details()
r.calculate_bill()

c.display_details()
c.calculate_bill()

a.display_details()
a.calculate_bill()
