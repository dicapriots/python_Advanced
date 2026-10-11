class A:
    def show(self):
        return "A.show"
    def run(self):
        return self.show()

class B(A):
    def show(self):
        return "B.show"

print(A().run())
print(B().run())