from abc import ABC, abstractmethod

# Base class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

# Extended shape classes
class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r ** 2

class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s ** 2

# Calculator
def print_area(shape: Shape):
    print("Area:", shape.area())

# Usage
print_area(Circle(3))   # Output: Area: 28.26
print_area(Square(4))   # Output: Area: 16
