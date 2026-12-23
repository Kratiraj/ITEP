# Bank Account
# Create a class BankAccount with fields: accountNumber, holderName, balance.
# Use setters to assign values. Add a method to display balance.

class BankAccount:

    def __init__(self,accountNumber,holderName,balance):
        self.__accountNumber = accountNumber
        self.__holderName = holderName
        self.__balance = balance

    def set_accNumber(self,accountNumber):
        self.__accountNumber = accountNumber

    def set_holderName(self,holderName):
        self.__holderName = holderName

    def set_balance(self,balance):
        self.__balance = balance

    def display(self):
        print(f"{self.__accountNumber}\n{self.__holderName}\n{self.__balance}")

acc = BankAccount(901018210002017,"Kratiraj",2500)
acc.set_accNumber(901018210002017)
acc.set_holderName("sisodiya")
acc.set_balance(6500)

acc.display()
