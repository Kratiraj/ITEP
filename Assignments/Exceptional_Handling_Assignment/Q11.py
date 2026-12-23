# Q11. Multiple threads with one Lock

# Create four threads that access a shared list.

# Each thread should:
# - Acquire a lock.
# - Append 5 elements to the list.
# - Release the lock.
# Verify the final list length.



from threading import Thread,Lock
import threading

class demo(Thread):
    def __init__(self):
        self.lock=Lock()
        self.a = []

    def run1(self):
        self.lock.acquire()

        for i in range(6):
            self.a.append(i)
            print(i)
    
        self.lock.release()

    def alen(self):
        print(f"Final list : {self.a}\nLenght of list : {len(self.a)}")

t=demo()

a=Thread(target=t.run1)
b=Thread(target=t.run1)
c=Thread(target=t.run1)
d=Thread(target=t.run1)
e=Thread(target=t.run1)



a.start()
b.start()
c.start()
d.start()
e.start()
a.join()
b.join()
c.join()
d.join()
e.join()

t.alen()