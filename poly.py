class shape:
    def __init__(self, area):
        self.area = area

class circle(shape):
    def __init__(self, r):
        self.r = r

    def  area(self):
        self.area = 3.14 *r*r
        return self.area 
     
class rectangle(shape):
    def __init__(self, w, b):
        self.w = w
        self.b = b

    def area(self):
        self.area = w*b
        return self.area
class square(shape):
    def __init__(self, a): 
        self.a = a

    def area(self):
        self.area = a*a
        return self.area
    
r = float(input(f"enter the value of r:"))
w =float(input(f"enter the value of w:"))
b = float(input(f"enter the value of b:"))
a = float(input(f"enter the value of a:"))
c = circle(r)
rect = rectangle(w, b)
sqr = square(a)
print(f"area of circle:  {c.area():.2f}")
print(f"area of rectangle: {rect.area():.2f}")
print(f"area of square:  {sqr.area():.2f}")




# 
            


