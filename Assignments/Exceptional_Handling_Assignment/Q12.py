# Q12. Demonstrate RLock

# Create a class BankAccount.

# Implement:
# - deposit()
# - withdraw()
# - display_balance()
# Make withdraw() call display_balance() internally.

# Use RLock to avoid deadlock when the same thread acquires the same lock again.


from threading import RLock

class BankAccount:
    def __init__(self):
        self.lock = RLock()
        self.balance = 50000

    def deposit(self, amount):
        with self.lock:
            if amount > 0:
                self.balance += amount
                print(f"Amount Deposited: {amount}")
                self.display_balance()
            else:
                print("Invalid Amount")

    def withdraw(self, amount):
        with self.lock:
            if amount > self.balance:
                print("Insufficient Balance")
            else:
                self.balance -= amount
                print(f"Amount Withdrawn: {amount}")

       
                self.display_balance()

    def display_balance(self):
        with self.lock:
            print(f"Current Balance: {self.balance}")



b = BankAccount()


b.deposit(10000)
b.withdraw(5000)
b.display_balance()
