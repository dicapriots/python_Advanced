class Car:

    Petrol = True
    Diesel = False
    EV = False

    def __init__(self,name:str):
        print(f"The {name} is manufactured")
        self.name = name


    @classmethod
    def method1(cls,var:int):
        cls.var = var
        print("Printing from class method",var)

    @staticmethod
    def method2():
        print("Printing from static method")


Car1 = Car("Audi")
Car1.method2()
print(Car1.__dict__)