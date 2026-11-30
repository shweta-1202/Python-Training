ask_rad = float(input("Please Enter the Radius : "))
class Circle : 
    pi = 3.14 
    def __init__(self,radius):
        self.radius = radius

    def calcArea (self):
        return self.pi*(self.radius**2)


circle_1 = Circle(ask_rad)

print(circle_1.calcArea())