"""
class A:
    count = 0

a1 = A()
a2 = A()
a1.count += 1
print(a1.count, a2.count, A.count)


class A:
    items = []

a1 = A()
a2 = A()
a1.items.append("x")
print(a1.items, a2.items, A.items)"""

class A:
    items = []

a1 = A()
a2 = A()
a1.items = a1.items + ["x"]
print(a1.items, a2.items, A.items)