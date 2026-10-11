class Car:

    def __init__(self,name:str,fuel:str):
        self.name = name
        self.fuel = fuel

    def start(self):
        print(f"{self.name}({self.fuel} Car) is started")


    def stop(self):
         print(f"{self.name}({self.fuel} Car) is stoped")



if __name__  == "__main__":

    bmw = Car("BMW","petrol")
    bmw.start()
    bmw.stop()
    print(bmw.__dict__)

