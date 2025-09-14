class Car:
    def start(self):
        print("the engine is starting")

class Gascar(Car):
    def start(self):
        print("starting gas engine")

class Electric(Car):
    def start(self):
        print("electric car starting")

def drive(c1:Car):
    c1.start()

g1=Gascar()
e1=Electric()

drive(g1)
drive(e1)
