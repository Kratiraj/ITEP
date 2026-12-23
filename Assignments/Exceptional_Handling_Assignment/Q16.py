import threading
import queue
import time

q = queue.Queue()

def producer():
    for i in range(1, 11):
        print("Produced:", i)
        q.put(i)
        time.sleep(0.5)

    q.put(None)


def consumer():
    while True:
        item = q.get()

        if item is None:
            q.task_done()
            break

        print("Consumed:", item)
        q.task_done()


t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()

t1.join()
t2.join()

print("All tasks completed!")