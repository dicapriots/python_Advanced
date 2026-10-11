class Vehicle:
    wheels = 4
    def __init__(self, name):
        self.name = name
    def describe(self):
        return f"{self.name} has {self.wheels} wheels"

class Bike(Vehicle):
    wheels = 2

v = Vehicle("Car")
b = Bike("BMX")
print(v.describe())
print(b.describe())