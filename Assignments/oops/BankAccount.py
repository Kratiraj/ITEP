#Bank Account
#Create a class BankAccount with fields: accountNumber, holderName, balance.
#Use setters to assign values. Add a method to display balance.


class bankAccount:

    def __init__(self,acc=0,holdername="",balance=0):
        self.__accountnumber=acc
        self.__holdername=holdername
        self.__balance=balance

    def set1(self,acc):
        self.__accountnumber=acc
    def set2(self,holdername):
        self.__holdername=holdername
    def set3(self,balance):
        self.__balance=balance

    def get(self):
                  print(f"Account Number :{self.__accountnumber}")
                  print(f"Account HolderName :{self.__holdername}")
                  print(f"Account Balance :{self.__balance}")

obj = bankAccount()
obj.set1(901018210002017)
obj.set2("Kratiraj")
obj.set3(250000)
obj.get()