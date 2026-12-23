# Q10. Implement Lock

# Create a bank account class with:
# balance = 10000



# Create two threads:
# - Thread 1 withdraws ₹7000.
# - Thread 2 withdraws ₹5000.
# Use Lock to prevent inconsistent balance updates.

from threading import Thread,Lock


class bank(Thread):
    def __init__(self):
        self.lock=Lock()
        self.balance = 10000

    def withdraw(self,amount):
        self.lock.acquire()
        if amount>self.balance:
            print("Insufficient Balance...")
        else:
            self.balance-=amount
            print(f"{amount} Withdraw...")

        self.lock.release()

b = bank()
t = Thread(target=b.withdraw,args=[500])
s=Thread(target=b.withdraw,args=[5000])


t.start()
s.start()