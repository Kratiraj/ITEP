# Q9. Demonstrate race condition

# Create a global variable:
# counter = 0



# Create two threads that increment the counter 1,000,000 times each.
# - Execute without a lock.
# - Execute with a lock.
# - Compare the results.


from threading import Thread , Lock



counter=0
class Count:
    def __init__(self):
        self.lock = Lock()


    def increment(self):
        global counter
        for _ in range(100):
            counter+=1
        print(counter)
    
    def increment_with_lock(self):
        self.lock.acquire()
        global counter
        for _ in range(100):
            
            counter+=1
        print(counter)
        self.lock.release()
    

t1=Count()
t =Thread(target = t1.increment)
t2=Thread(target=t1.increment_with_lock)
t.start()
t2.start()