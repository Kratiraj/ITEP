"""9. ATM Machine Simulation
Problem

Design ATM software.

Requirements

Each account should have:

account number
PIN
balance
__________________
Functionalities
Login verification
Withdraw
Deposit
Change PIN
Mini statement
__________________
Additional Challenge

Lock account after 3 wrong PIN attempts.
____________________________

Concepts Practiced
encapsulation mindset
validations
object state"""

class Atm:

    
    def __init__(self,acno,pin,balance):
        self.__acno=acno
        self.__pin=pin
        self.__balance=balance
        self.__login=False
        self.__ct=1
        self.__list=[]
        self.__locked=False

    def LoginVerification(self,t):
        print("_"*50)
        if self.__locked:
           return
        if self.__pin==t and self.__ct<3 :
            self.__login=True
            self.__ct=0
            print("Login Successfully...")
        elif self.__ct==2:
            print("Account locked 3 Wrong Attempt ...")
            self.__locked=True
        else:
            self.__ct+=1
            print("Invalid Pin...")
       

    def withdraw(self,t):
    
        if self.__login==True:
            if self.__balance-t>=0 and t>0:
                self.__balance-=t
                self.__login=False
                self.__list.append(f"withdraw : {t}")
                print("Withdraw Successfull...")
            else:
                print("Withdraw amout Invalid...")
        else:
            print("Without Pin  withdrawal not possible... ")

    def deposit(self,t):
        if self.__login==True:
            if t>0:
                self.__balance+=t
                self.__login=False
                self.__list.append(f"Deposit : {t}")
                print("Deposit successfully...")
            else:
                print("Deposit amount Invalid...")
        else:
            print('Without Pin deposit no possible...')


    def changePin(self,t):
        if self.__login==True:
          if t>0:
            self.__pin=t
            self.__login=False
            print("Pin Change Successfully...")
          else:
              print('New Pin is not valid...')
        else:
            print("Pin verification nedeed...")

    def display(self):
        print(self.__pin)

    def ministatement(self):
      if self.__pin==True:
        print("____________________Mini statement_________________________")
        print(self.__list)
      else:
          print("To check Mini statement Pin Verification is needed...")

    

a1=Atm("Ac1234",123456,10000)

a1.LoginVerification(123456)
a1.withdraw(5000)
a1.LoginVerification(123456)
a1.deposit(1000)

a1.LoginVerification(123456)
a1.changePin(12345)
a1.display()
a1.LoginVerification(123456)
a1.LoginVerification(123456)
a1.LoginVerification(123456)
a1.LoginVerification(123456)
a1.ministatement()




    

        