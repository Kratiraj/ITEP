# Q5. Use join()

# Create two threads:
# - First thread prints numbers 1–10.
# - Second thread prints numbers 11–20.
# Ensure the main thread waits until both threads finish before printing Main thread completed.

from threading import Thread,current_thread
import threading


class first(Thread):
    def run(self):
        for _ in range(1,11):
            print(_,current_thread().name)

class second(Thread):
    def run(self):
        for _ in range(11,21):
            print(_,current_thread().name)


t1=first()
t2=second()

t1.name = "T1"
t2.name = "T2"


print("Main Thread Start")
t1.start()
t1.join()
t2.start()
t2.join()


print("Main Thread End")