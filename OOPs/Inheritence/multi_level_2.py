class A:
    def __init__(self):
        print("A: x =", getattr(self, "x", "unset"))
        self.x = 1

class B(A):
    def __init__(self):
        self.x = 99
        super().__init__()
        print("B: x =", self.x)

B()