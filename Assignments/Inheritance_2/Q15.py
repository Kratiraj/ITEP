# 15. Payment Processing System
# Problem Statement

# Payment methods process payments differently.

# Create:

# abstract class Payment

# Child:

# CreditCard
# DebitCard
# UPI


from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def process_payment(self):
        pass



class CreditCard(Payment):

    def process_payment(self):
        card = input("Enter Credit Card Number: ")
        cvv = input("Enter CVV: ")
        amount = float(input("Enter Amount: "))

        if card == "123456789" and cvv == "123":
            print("Credit Card Payment Successful!")
            print("Paid Amount:", amount)
        else:
            print("Invalid Card Details!")



class DebitCard(Payment):

    def process_payment(self):
        card = input("Enter Debit Card Number: ")
        pin = input("Enter PIN: ")
        amount = float(input("Enter Amount: "))

        if card == "987654321" and pin == "1234":
            print("Debit Card Payment Successful!")
            print("Paid Amount:", amount)
        else:
            print("Invalid Card Details!")


class UPI(Payment):

    def process_payment(self):
        upi = input("Enter UPI ID: ")
        pin = input("Enter UPI PIN: ")
        amount = float(input("Enter Amount: "))

        if upi == "user@upi" and pin == "1234":
            print("UPI Payment Successful!")
            print("Paid Amount:", amount)
        else:
            print("Invalid UPI Details!")



print("1. Credit Card Payment")
print("2. Debit Card Payment")
print("3. UPI Payment")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    obj = CreditCard()

elif choice == 2:
    obj = DebitCard()

elif choice == 3:
    obj = UPI()

else:
    print("Invalid Choice!")
    exit()

obj.process_payment()
