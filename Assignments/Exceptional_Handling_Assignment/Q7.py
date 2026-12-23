# Q7. Thread using target and class

# Implement the same task using two approaches:
# 1. Thread(target=function)
# 2. Inheriting from Thread class.
from threading import Thread

class Task(Thread):
    def run(self):
        print("Task Thtread .....")


def task():
    print("Task Using Function...")

t1 = Thread(target=task)
t2=Task()

t2.start()

t1.start()
