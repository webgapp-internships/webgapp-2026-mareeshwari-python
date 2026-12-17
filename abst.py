from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class circle(shape):
    def __init__(self, radius):
        self.radius = radius 
    def area(self):
        return  3.14 *self.radius*self.radius
    
class incompleteshape(shape):
    pass
r = int(input("enter circle radius:"))
c = circle(r)
print(f"circle area: {c.area():.2f}")