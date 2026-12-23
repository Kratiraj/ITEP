# Q13. Demonstrate Deadlock

# Create two locks:
# lock1 = Lock()lock2 = Lock()



# Create two threads:
# - Thread 1 acquires lock1 and then tries to acquire lock2.
# - Thread 2 acquires lock2 and then tries to acquire lock1.
# Observe the deadlock. Then fix it by acquiring locks in a consistent order.


# from threading import Thread, Lock
# import time

# lock1 = Lock()
# lock2 = Lock()

# def thread_one():
#     lock1.acquire()
#     print("Thread 1 acquired lock1")

#     time.sleep(1)

#     print("Thread 1 waiting for lock2")
#     lock2.acquire()

#     print("Thread 1 acquired lock2")

#     lock2.release()
#     lock1.release()


# def thread_two():
#     lock2.acquire()
#     print("Thread 2 acquired lock2")

#     time.sleep(1)

#     print("Thread 2 waiting for lock1")
#     lock1.acquire()

#     print("Thread 2 acquired lock1")

#     lock1.release()
#     lock2.release()


# t1 = Thread(target=thread_one)
# t2 = Thread(target=thread_two)

# t1.start()
# t2.start()

# t1.join()
# t2.join()




from threading import Thread, Lock

lock1 = Lock()
lock2 = Lock()

def thread_one():
    lock1.acquire()
    print("Thread 1 acquired lock1")

    lock2.acquire()
    print("Thread 1 acquired lock2")

    print("Thread 1 executing")

    lock2.release()
    lock1.release()


def thread_two():
    lock1.acquire()
    print("Thread 2 acquired lock1")

    lock2.acquire()
    print("Thread 2 acquired lock2")

    print("Thread 2 executing")

    lock2.release()
    lock1.release()


t1 = Thread(target=thread_one)
t2 = Thread(target=thread_two)

t1.start()
t2.start()

t1.join()
t2.join()

print("Main thread completed")