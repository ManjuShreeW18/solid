from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
        
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
        
    def area(self):
        
        print("the area of circles is:")
        return 3.14*self.radius*self.radius
    
class Rect(Shape):
    def __init__(self,len,wid):
        self.len=len
        self.wid=wid

    def area(self):
        print("the area of rect is:")
        return self.len*self.wid

c1=Circle(2)
print(c1.area())
r1=Rect(2,3)
print(r1.area())



    
