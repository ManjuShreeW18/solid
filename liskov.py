class Car:
    def start(self):
        print("the engine is starting")

class Gascar(Car):
    def start(self):
        print("starting gas engine")

class Electric(Car):
    def start(self):
        print("electric car starting")

def drive(Car):
    Car.start()

g1=Gascar()
e1=Electric()

drive(g1)
drive(e1)
