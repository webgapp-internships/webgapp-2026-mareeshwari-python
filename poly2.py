class shape:
    def __init__(self, area):
        self.area = area

class circle(shape):
    def __init__(self):
        self.r = 6

    def area(self):
         return 3.14 *self.r*self.r
class rectangle(shape):
    def __init__(self):
        self.w = 8
        self.b = 7

    def area(self):
        return self.w*self.b
    
class square(shape):
    def __init__(self):
        self.a = 3

    def area(self):
        return  self.a*self.a 
        
c = circle() 
rect = rectangle()
sqr = square()
 
while True:   
 print("1.area of circle:")
 print("2.area of rectangle:")
 print("3.area of square:") 
 choice = int(input("enter your choice:"))



 if choice == 1:
    c = circle()
    print("area of circle:", c.area())
 elif choice == 2:
    rect = rectangle()
    print("area of rectangle:", rect.area())
 elif choice == 3:
    sqr = square()
    print("area of square:", sqr.area())
 else:
    print("invalid choice!")
    
    

