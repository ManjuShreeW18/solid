# superclass class should be implemented by subclasses
class NonflyBird:
    def fly(self):
        print("i cant fly")

class Flybird(NonflyBird):
    def fly(self):
        print("i can fly high")

class Sparrow(Flybird):
    
        pass

class Ostritch(NonflyBird):

        pass

def make_fly(b1:Flybird):
    b1.fly()

s1=Sparrow()
o1=Ostritch()

make_fly(s1)

