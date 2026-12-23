from threading import Thread
import time


class first(Thread):
    def run(self):
        for i in range(5):
            print("Cheeku....")
            time.sleep(1.1)



class second(Thread):
    def run(self):
        for i in range(5):
            print("peeku...")
            time.sleep(1.5)


t1=first()
t2=second()

t1.start()
t2.start()
