# 22. Payment Gateway

# Abstract class Payment.

# Derived:

# CreditCard
# UPI
# Wallet

# Implement payment processing.


from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class CreditCard(Payment):
    def __init__(self,amount):
        self.amount = amount


    def pay(self):
        if self.amount > 5000:
            charge = self.amount * 5/100
            print("--"*50)
            print(f"Total Amount : {self.amount}\nCC charge : {charge}")

class UPI(Payment):
    def __init__(self,amount):
            self.amount = amount

    def pay(self):
        if self.amount > 5000 and self.amount<10000:
              charge = self.amount*2/100
              print("--"*50)
              print(f"Total Amount : {self.amount}\nUPI Charge : {charge}")

        elif self.amount > 10000 and self.amount<20000:
                charge = self.amount*5/100
                print("--"*50)
                print(f"Total Amount : {self.amount}\nUPI Charge : {charge}")
                
        else:
            charge = self.amount*10/100
            print("--"*50)
            print(f"Total Amount : {self.amount}\nUPI Charge : {charge}")


class Wallet(Payment):
     def pay(self):
          print("--"*50)
          print(f"Payment Done BY Wallet ")


credit = CreditCard(6500)
credit.pay()
upi = UPI(8500)
upi.pay()
wallet = Wallet()
wallet.pay()