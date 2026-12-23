# 23. Banking Withdrawal System
# Problem Statement

# Withdrawal rules vary by account type.

# Create:

# abstract class Account

# Child:

# SavingsAccount
# CurrentAccount

from abc import ABC , abstractmethod

class Account(ABC):
    def __init__(self,acc_name,acc_no,balance):
        self.__acc_name = acc_name
        self.__acc_no = acc_no
        self.__balance = balance
        # self.__amount = amount


    def get_name(self):
        return self.__acc_name

    def get_accNo(self):
        return self.__acc_no

    def get_balance(self):
        return self.__balance

    def set_balance(self,balance):
        self.__balance=balance

    @abstractmethod
    def withdraw(self,amount):
        pass

    def display_details(self):
        
        print("Account Holder:", self.__acc_name)
        print("Account Number:", self.__acc_no)
        print("Balance:", self.__balance)


class SavingAccount(Account):
    def __init__(self, acc_name, acc_no, balance):
        super().__init__(acc_name, acc_no, balance)
        self.__withdraw_limit = 20000

    def withdraw(self, amount):
        print("\nSaving Account....")

        if amount<=0:
            print("Invalid Amount..")

        elif amount<=self.get_balance() and amount<=self.__withdraw_limit:
            balance = self.get_balance()-amount
            self.set_balance(balance)
            print("Withdrawal Successful")
            print("Withdrawn Amount:", amount)
            print("Remaining Balance:", self.get_balance())
        else:
            print("Withdrawal Failed")
            print("Withdrawal limit is 20000 or available balance")


class CurrentAccount(Account):
    def __init__(self, acc_name, acc_no, balance):
        super().__init__(acc_name, acc_no, balance)
        self.__withdraw_limit = 50000

    def withdraw(self, amount):
        print("\nCurrent Account....")

        if amount<=0:
            print("Invalid Amount..")

        elif amount<=self.get_balance() and amount<=self.__withdraw_limit:
            balance = self.get_balance()-amount
            self.set_balance(balance)
            print("Withdrawal Successful")
            print("Withdrawn Amount:", amount)
            print("Remaining Balance:", self.get_balance())
        else:
            print("Withdrawal Failed")
            print("Withdrawal limit is 20000 or available balance")

s = SavingAccount("Kratiraj",901018210002017,75000)
s.display_details()
s.withdraw(2500)


c = CurrentAccount("Kratiraj",901018210002017,100000)
c.withdraw(25000)