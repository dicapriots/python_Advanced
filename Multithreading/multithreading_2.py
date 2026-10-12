from threading import Thread
from time import sleep


def Hello():
    for _ in range(25):
        print("HELLO",_)


def Hi():
    for _ in range(25):
        print("HI",_)

sleep(0.5)
t1 = Thread(target=Hello)
sleep(0.5)
t2 = Thread(target=Hi)

t1.start()
t2.start()
