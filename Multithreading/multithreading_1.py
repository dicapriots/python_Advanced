from threading import Thread
class Hi(Thread):

    def run(self):
        for i in range(25):
            print("HI",i+1)


class Hello(Thread):

    def run(self):
        for i in range(25):
            print("HELLO",i+1)


obj1 = Hi()
obj2 = Hello()

obj1.start()
obj2.start()


obj1.join()
obj2.join()

print("Both finished")
