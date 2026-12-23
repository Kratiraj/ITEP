# Q1. Create your first thread

# Create a program that:
# - Creates two threads.
# - Thread 1 prints numbers from 1 to 10.
# - Thread 2 prints alphabets from A to J.
# - Both threads should execute concurrently.


from threading import Thread,current_thread

class numbers(Thread):
    def run(self):
        for i in range(1,11):
            print(i,current_thread().name)

class alphabet(Thread):
    def run(self):
        for i in range(1,11):
            print(chr(64+i),current_thread().name)


t1=numbers()
t2=alphabet()

t1.name = "first"
t2.name = "Second"
t1.start()
t2.start()