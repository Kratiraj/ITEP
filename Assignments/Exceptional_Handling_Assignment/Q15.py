
# Q15. Thread-safe shared counter

# Create a counter class with:
# - increment()
# - decrement()
# - get_value()
# Execute 10 threads, each performing 10,000 operations.

# Ensure the final result is correct using synchronization.
from threading import Thread,Lock
count = 0
class counter:
    def __init__(self):
        self.lock = Lock()


    def increment(self):
        self.lock.acquire()
        global count
        for _ in range(12):
            count+=1
        print(count)
        # self.get_value()
        self.lock.release()

    def decrement(self):
        self.lock.acquire()
        global count
        for i in range(12):
            count-=1
        print(count)
        # self.get_value()
        self.lock.release()

    def get_value(self):
        return count


b = counter()
for _ in range(10):
    a=Thread(target=b.increment)
    a.start()




# c=Thread(target=b.decrement)

# a.start()
# c.start()