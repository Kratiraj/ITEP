# 7. Write a Java program to create a class called "Bank" with a collection of accounts and methods to add and remove accounts, and to deposit and withdraw money. Also define a class called "Account" to maintain account details of a particular customer.
class Account:
    def __init__(self,account_number,name,balance):
        self.__account_number = account_number
        self.__name = name
        self.__balance = balance

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    def withdraw(self,amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully")
        else:
            print("Invalid amount")

    def get_balance(self):
        return self.__balance

    def display(self):
        print("Account Number:",self.__account_number)
        print("Name:",self.__name)
        print("Balance:",self.__balance)

class Bank:
    def __init__(self):
        self.__accounts = []

    def add_account(self,account):
        self.__accounts.append(account)
        print("Account added successfully")

    def remove_account(self,account_number):
        for account in self.__accounts:
            if account.__account_number == account_number:
                self.__accounts.remove(account)
                print("Account removed successfully")
                return
        print("Account not found")

    def display_accounts(self):
        for account in self.__accounts:
            account.display()
