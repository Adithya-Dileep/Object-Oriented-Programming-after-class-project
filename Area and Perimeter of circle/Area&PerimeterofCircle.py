import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius**2
    def perimeter(self):
        return 2 * math.pi * self.radius
radius = float(input("Input the radius of the circle: "))
circle = Circle(radius)
area = circle.area()
perimeter = circle.perimeter()
print("Area of the circle:", area)
print("Perimeter of the circle:", perimeter)