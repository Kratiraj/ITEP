# Q4. Identify the current thread

# Create five threads and print:
# - Thread name.
# - Thread ID.
# - Whether the thread is alive.
# - Main thread name.
# Use current_thread(), getName() alternatives where appropriate, ident, and is_alive().


import threading
from threading import Thread,current_thread


class demo(Thread):
    def run(self):
        print("Thread is running.....")
        print(f"Current Thread :{current_thread().name}")
        print(f"Id Thread : {threading.get_ident()}")

main = threading.main_thread()
print(main.name)

t1 =demo()
t2=demo()
t3=demo()
t4=demo()
t5=demo()

t1.name="T1"
t2.name="T2"
t3.name="T3"
t4.name="T4"
t5.name="T5"

print(t1.is_alive())
t1.start()
print(t1.is_alive())

print(t2.is_alive())
t2.start()
print(t2.is_alive())

print(t3.is_alive())
t3.start()
print(t3.is_alive())

print(t4.is_alive())
t4.start()
print(t4.is_alive())

print(t5.is_alive())
t5.start()
print(t5.is_alive())
