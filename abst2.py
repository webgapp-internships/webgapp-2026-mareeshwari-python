from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
    def perimeter(self):
        pass
class circle(shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 *self.radius *self.radius
    def perimeter(self):
        return 2* 3.14 * self.radius
class rectangle(shape):
    def __init__(self, w, l):
        self.w = w
        self.l = l
    def area(self):
        return self.w*self.l
    def perimeter(self):
        return 2 + self.l*self.w
class square(shape):
    def __init__(self, a):
        self.a = a
    def area(self):
        return self.a*self.a
    def perimeter(self):
        return 4*self.a
class incompleteshape(shape):
    pass
r =float(input("enter the value of radius:"))
w = float(input("enter the value of w:"))
l = float(input("enter the value of l:"))
a = float(input("enter the value of a:"))
c = circle(r)
rect = rectangle(w,l)
sqr = square(a)
print(f"area of circle:  {c.area():.2f}")
print(f"perimeter of circle: {c.perimeter():.2f}")
print(f"area of rectangle: {rect.area():.2f}")
print(f"perimeter of rectangle: {rect.perimeter():.2f}")
print(f"area of square:  {sqr.area():.2f}")
print(f"perimeter of square: {sqr.perimeter():.2f}")


