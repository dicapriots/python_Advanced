class A:
    def __init__(self):
        print("A start")
        self.x = 1
        print("A end")

class B(A):
    def __init__(self):
        print("B start")
        super().__init__()
        self.y = 2
        print("B end")

class C(B):
    def __init__(self):
        print("C start")
        super().__init__()
        self.z = 3
        print("C end")

c = C()
print(c.__dict__)