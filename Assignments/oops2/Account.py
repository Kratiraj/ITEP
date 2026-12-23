"""2. Bank Account Simulation
Problem

Design a banking system using OOP.

Requirements

Each account should contain:

account number
holder name
balance
----------
Functionalities
Deposit money
Withdraw money
Prevent withdrawal if balance insufficient
Display account summary
Maintain bank-wide interest rate as class variable
Add static method to validate minimum balance rule

--------------------
Concepts Practiced
object state management
static methods
class variables
validations"""

class Account:
    interest=6
    Min_balance=1000

    def __init__(self,accountnumber,name,balance):
         self.__acc=accountnumber
         self.__holdername=name
         self.__balance=balance

    def withdraw(self,amt):

         if self.__balance-amt >=Account.Min_balance and amt>0:
          self.__balance-=amt
          print(f"{amt} Withdraw successfull....")
         elif self.__balance-amt < Account.Min_balance and amt>0:
             print("Minimum balance should be Maintain..")
         else:
             print("Invalid amount ....")

    def deposit(self,amt):
         if amt>0:
          self.__balance+=amt
          print(f"{amt} deposit successfully....")
         else:
             print("Invalid amount...")


    def display(self):
        print("_"*50)
        print(f"Account Number : {self.__acc}")
        print(f"Account Holder Name : {self.__holdername}")
        print(f"Account Balance : {self.__balance}")
        print(f"Interest Rate is :{Account.interest}")


    @staticmethod
    def Minmum_balance(self):
        if self>=Account.Min_balance:
            print("Minimum Balanced is sufficient...")
        else:
            print("Minimum balance is insufficient...")

    def get(self):
        return self.__balance




a1=Account("Ac12345","gourav",100)
a1.display()  
a1.withdraw(500)
a1.deposit(100)
a1.display()
Account.Minmum_balance(a1.get())
    
