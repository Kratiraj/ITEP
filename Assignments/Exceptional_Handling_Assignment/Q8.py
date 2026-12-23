# Q8. Sleep and execution

# Create three threads that print their names five times.

# Use time.sleep() with different delays and observe the execution order.
from threading import Thread
import time

def first():
    for _ in range(5):
        print("First Is Running....")
        time.sleep(5)

def second():
    for _ in range(5):
        print("Second Is Running....")
        time.sleep(7)

def third():
    for _ in range(5):
        print("Third Is Running....")
        time.sleep(8)


t1=Thread(target=first)
t2=Thread(target=second)
t3=Thread(target=third)

t1.start()
t2.start()
t3.start()

