"""7. Write a Java program to create a class called "Bank" with a collection of accounts
 and methods to add and remove accounts, and to deposit and withdraw money. 
 Also define a class called "Account" to maintain account details of a particular customer.

class Bank:
    list=[]
    def add_account(self,t):
        list.append(t)

    def removeacc(self,t):
        if self in list:
            list.remove()
class Account:

    def __init__(self,Accno ,name,amount):
        self.accountNo=Accno
        self.name=name
        self.__amount=amount
        Bank.add_account(self)

    def deposit(self,amt):
        self.__amount=self.__amount+amt

    def withdraw(self,amt):
        self.__amount=self.__amount-amt

    def get(self):
        return self.__amount


c1=Account(101,"gourav",25000)
print(list)
"""


class Bank:

    def __init__(self):
        self.accounts = []

    # Add account
    def add_account(self, account):
        self.accounts.append(account)
        print("Account added successfully!")

    # Remove account
    def remove_account(self, accno):
        for account in self.accounts:
            if account.accountNo == accno:
                self.accounts.remove(account)
                print("Account removed successfully!")
                return

        print("Account not found!")

    # Display all accounts
    def display_accounts(self):
        if not self.accounts:
            print("No accounts available!")
            return

        for account in self.accounts:
            account.display()

    # Deposit money
    def deposit_money(self, accno, amount):
        for account in self.accounts:
            if account.accountNo == accno:
                account.deposit(amount)
                return

        print("Account not found!")

    # Withdraw money
    def withdraw_money(self, accno, amount):
        for account in self.accounts:
            if account.accountNo == accno:
                account.withdraw(amount)
                return

        print("Account not found!")


class Account:

    def __init__(self, Accno, name, amount):
        self.accountNo = Accno
        self.name = name
        self.__amount = amount

    # Deposit
    def deposit(self, amt):
        if amt > 0:
            self.__amount += amt
            print("Amount deposited:", amt)
        else:
            print("Invalid amount!")

    # Withdraw
    def withdraw(self, amt):
        if 0 < amt <= self.__amount:
            self.__amount -= amt
            print("Amount withdrawn:", amt)
        else:
            print("Insufficient balance or invalid amount!")

    # Get balance
    def get(self):
        return self.__amount

    # Display account details
    def display(self):
        print("\nAccount Number:", self.accountNo)
        print("Customer Name:", self.name)
        print("Account Balance:", self.__amount)
        print("----------------------------")


# Main program

bank = Bank()

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Add Account")
    print("2. Remove Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Display All Accounts")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        accno = int(input("Enter Account Number: "))
        name = input("Enter Customer Name: ")
        amount = float(input("Enter Initial Balance: "))

        account = Account(accno, name, amount)
        bank.add_account(account)

    elif choice == 2:
        accno = int(input("Enter Account Number: "))
        bank.remove_account(accno)

    elif choice == 3:
        accno = int(input("Enter Account Number: "))
        amount = float(input("Enter Deposit Amount: "))
        bank.deposit_money(accno, amount)

    elif choice == 4:
        accno = int(input("Enter Account Number: "))
        amount = float(input("Enter Withdrawal Amount: "))
        bank.withdraw_money(accno, amount)

    elif choice == 5:
        bank.display_accounts()

    elif choice == 6:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice! Please try again.")
