class A:
    def hi(self): print("A")

class B(A):
    def hi(self):
        print("B")
        super().hi()

class C(A):
    def hi(self):
        print("C")
        super().hi()

class D(B, C):
    def hi(self):
        print("D")
        super().hi()

D().hi()
print([c.__name__ for c in D.__mro__])
print(D.__mro__)

