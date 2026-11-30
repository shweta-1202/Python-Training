import math

class circle:
    pie = math.pi

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 2*self.pie*self.radius


r = float(input("Enter radius of circle: "))

c1 = circle(r)

print("Perimeter of circle is:", round(c1.area(), 2))