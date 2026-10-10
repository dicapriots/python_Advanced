class pCar:

    Fuel = "Petrol"

    def start(self):
        print("Started the Car")

    def stop(self):
        print("Stopped the Car")



if __name__ == "__main__" :
    car1 = pCar()
    car1.start()
    print(pCar.Fuel.upper())